"""
Company scoring and ranking
"""
from typing import List, Dict
from datetime import datetime, timedelta
from core.models import SignalMatch, CompanyResult, Tier
from core.config import config


class CompanyScorer:
    """Score and rank companies"""
    
    async def score_companies(self, company_map: Dict[str, List[SignalMatch]]) -> List[Dict]:
        """Score each company"""
        scored = []
        
        for key, matches in company_map.items():
            score = self._calculate_score(matches)
            
            company_data = {
                "key": key,
                "company": matches[0].company,
                "domain": matches[0].domain,
                "location": self._get_location(matches),
                "score": score,
                "matches": matches
            }
            scored.append(company_data)
        
        # Sort by score
        scored.sort(key=lambda x: x["score"], reverse=True)
        
        return scored
    
    async def assign_tiers(self, scored: List[Dict]) -> List[CompanyResult]:
        """Assign tiers and format results"""
        results = []
        
        for rank, company_data in enumerate(scored, 1):
            matches = company_data["matches"]
            score = company_data["score"]
            
            # Assign tier
            tier = self._assign_tier(score, matches)
            
            # Get top signals
            top_signals = self._get_top_signals(matches)
            
            # Get modules
            modules = list(set(m for match in matches for m in match.stockly_alignment))
            
            result = CompanyResult(
                rank=rank,
                company=company_data["company"],
                domain=company_data["domain"],
                location=company_data["location"],
                score=score,
                tier=tier,
                num_signals=len(matches),
                top_signals=top_signals,
                matched_modules=modules,
                date_last_seen=self._get_latest_date(matches),
                signals=matches
            )
            results.append(result)
        
        return results
    
    def _calculate_score(self, matches: List[SignalMatch]) -> float:
        """Calculate composite score"""
        if not matches:
            return 0.0
        
        total_score = 0.0
        
        # Get signal weights
        signal_weights = {s["id"]: s["weight"] for s in config.signals}
        
        # Unique signals (avoid double-counting)
        seen_signals = set()
        
        for match in matches:
            signal_id = match.signal_id
            
            if signal_id not in seen_signals:
                weight = signal_weights.get(signal_id, 1.0)
                confidence = match.confidence
                recency_factor = self._recency_factor(match.published_at)
                
                signal_score = weight * confidence * recency_factor
                total_score += signal_score
                
                seen_signals.add(signal_id)
        
        # Diversity bonus (multiple different signals)
        diversity_bonus = min(len(seen_signals) * 0.5, 2.0)
        total_score += diversity_bonus
        
        return round(total_score, 2)
    
    def _recency_factor(self, published_at: str) -> float:
        """Calculate recency factor"""
        if not published_at:
            return 0.8  # Default
        
        try:
            pub_date = datetime.strptime(published_at, "%Y-%m-%d")
            days_ago = (datetime.now() - pub_date).days
            
            if days_ago <= 30:
                return 1.0
            elif days_ago <= 90:
                return 0.9
            elif days_ago <= 180:
                return 0.7
            else:
                return 0.5
        except:
            return 0.8
    
    def _assign_tier(self, score: float, matches: List[SignalMatch]) -> Tier:
        """Assign tier based on score and signals"""
        # Check if only low-strength signals
        strengths = [m.strength for m in matches]
        only_low = all(s in ["Conditional", "Low"] for s in strengths)
        
        if only_low:
            return Tier.WATCH
        
        if score >= 10:
            return Tier.HOT
        elif score >= 5:
            return Tier.WARM
        else:
            return Tier.WATCH
    
    def _get_top_signals(self, matches: List[SignalMatch], limit: int = 3) -> List[str]:
        """Get top signal names"""
        signal_weights = {s["id"]: s["weight"] for s in config.signals}
        
        sorted_matches = sorted(matches, key=lambda m: signal_weights.get(m.signal_id, 0), reverse=True)
        
        seen = set()
        top = []
        for match in sorted_matches:
            if match.signal_id not in seen:
                top.append(match.signal_name)
                seen.add(match.signal_id)
            if len(top) >= limit:
                break
        
        return top
    
    def _get_location(self, matches: List[SignalMatch]) -> str:
        """Get company location"""
        for match in matches:
            if hasattr(match, 'location') and match.location:
                return match.location
        return None
    
    def _get_latest_date(self, matches: List[SignalMatch]) -> str:
        """Get most recent date"""
        dates = [m.published_at for m in matches if m.published_at]
        if dates:
            return max(dates)
        return datetime.now().strftime("%Y-%m-%d")
