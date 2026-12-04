"""
Signal detection using hybrid approach (keywords + LLM)
"""
from typing import List
from core.models import Document, SignalMatch, MatchType, SignalStrength
from core.config import config
import re


class SignalDetector:
    """Hybrid signal detector"""
    
    def __init__(self):
        # Try to use Groq LLM for indirect detection
        self.llm = None
        self.llm_available = False
        
        try:
            from groq import Groq
            import os
            groq_key = os.getenv("GROQ_API_KEY")
            if groq_key:
                self.llm = Groq(api_key=groq_key)
                self.llm_available = True
                print("✅ Groq LLM initialized for indirect detection")
            else:
                print("⚠️  GROQ_API_KEY not found in environment")
        except ImportError:
            print("⚠️  Groq library not installed: pip install groq")
        except Exception as e:
            print(f"⚠️  LLM initialization failed: {e}")
        
        if not self.llm_available:
            print("    Using keyword-only detection (direct signals)")
        
        self.tokens_used = 0
    
    async def detect_signals(self, documents: List[Document]) -> List[SignalMatch]:
        """Detect all signals in documents"""
        all_matches = []
        
        for doc in documents:
            # Try direct detection first (fast)
            direct_matches = self._detect_direct(doc)
            all_matches.extend(direct_matches)
            
            # Then try indirect (LLM)
            indirect_matches = await self._detect_indirect(doc)
            all_matches.extend(indirect_matches)
        
        return all_matches
    
    def _detect_direct(self, doc: Document) -> List[SignalMatch]:
        """Fast keyword-based detection"""
        matches = []
        content_lower = doc.content.lower()
        
        for signal in config.signals:
            for keyword in signal["keywords"]:
                # Find keyword in content
                pattern = re.compile(r'[^.!?]*' + re.escape(keyword.lower()) + r'[^.!?]*[.!?]')
                sentences = pattern.findall(content_lower)
                
                if sentences:
                    # Get actual quote (preserve case)
                    quote = self._extract_quote(doc.content, keyword)
                    
                    if quote:
                        match = SignalMatch(
                            company=doc.company_name or "Unknown",
                            domain=self._extract_domain(doc.source_url),
                            signal_id=signal["id"],
                            signal_name=signal["name"],
                            strength=signal["strength"],
                            match_type=MatchType.DIRECT,
                            evidence_quote=quote,
                            source_type=doc.source,
                            source_url=doc.source_url,
                            published_at=doc.published_at,
                            confidence=0.95,
                            reason=f"Direct mention: '{keyword}'",
                            stockly_alignment=signal["stockly_modules"]
                        )
                        matches.append(match)
                        break  # One match per signal per document
        
        return matches
    
    async def _detect_indirect(self, doc: Document) -> List[SignalMatch]:
        """LLM-based indirect detection"""
        matches = []
        
        # Skip if LLM not available
        if not self.llm_available:
            return matches
        
        # Only check high-value signals for indirect (cost optimization)
        high_value_signals = [s for s in config.signals if s["weight"] >= 4]
        
        for signal in high_value_signals[:3]:  # Limit to top 3 for cost
            try:
                # Create prompt
                prompt = f"""You are Signal Radar, a GTM analyst for manufacturing.

Your job: Find buying signals for Stockly (AI inventory planning software).

RULES:
1. Look for business pain, not technology buzzwords
2. NEVER report a signal without a word-for-word quote from the source
3. Return ONLY valid JSON
4. Favor precision over recall

Signal: {signal["name"]}
Keywords: {", ".join(signal["keywords"])}

Does this job posting show this signal indirectly?
Return JSON: {{"match": true/false, "evidence_quote": "exact quote", "confidence": 0-1, "reason": "one line"}}

Content:
{doc.content[:1500]}"""

                # Call Groq API
                response = self.llm.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0,
                    max_tokens=200
                )
                
                result_text = response.choices[0].message.content
                self.tokens_used += 500  # Approximate
                
                # Parse JSON response
                import json
                data = json.loads(result_text)
                
                if data.get("match") and data.get("evidence_quote"):
                    # Verify quote exists in source
                    if self._verify_quote(doc.content, data["evidence_quote"]):
                        match = SignalMatch(
                            company=doc.company_name or "Unknown",
                            domain=self._extract_domain(doc.source_url),
                            signal_id=signal["id"],
                            signal_name=signal["name"],
                            strength=signal["strength"],
                            match_type=MatchType.INDIRECT,
                            evidence_quote=data["evidence_quote"],
                            source_type=doc.source,
                            source_url=doc.source_url,
                            published_at=doc.published_at,
                            confidence=data.get("confidence", 0.7),
                            reason=data.get("reason", "Indirect inference"),
                            stockly_alignment=signal["stockly_modules"]
                        )
                        matches.append(match)
                
            except Exception as e:
                print(f"⚠️  Error in indirect detection: {e}")
                continue
        
        return matches
    
    def _extract_quote(self, content: str, keyword: str, context: int = 60) -> str:
        """Extract quote with context around keyword"""
        lower_content = content.lower()
        keyword_pos = lower_content.find(keyword.lower())
        
        if keyword_pos == -1:
            return ""
        
        start = max(0, keyword_pos - context)
        end = min(len(content), keyword_pos + len(keyword) + context)
        
        quote = content[start:end].strip()
        return f"...{quote}..." if start > 0 or end < len(content) else quote
    
    def _verify_quote(self, content: str, quote: str) -> bool:
        """Verify quote exists in content"""
        # Remove quotes and ellipsis for comparison
        clean_quote = quote.replace("...", "").strip().strip('"')
        return clean_quote.lower() in content.lower()
    
    def _extract_domain(self, url: str) -> str:
        """Extract domain from URL"""
        import re
        match = re.search(r'https?://(?:www\.)?([^/]+)', url)
        return match.group(1) if match else None
