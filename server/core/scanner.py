"""
Main scanning orchestrator using LangGraph
"""
from typing import List, Dict, Optional
from datetime import datetime
import asyncio
from collections import defaultdict
import uuid

from core.models import ScanRequest, CompanyResult, SignalMatch, RunLog, Tier
from core.config import config
from sources.job_connector import JobConnector
from sources.sec_connector import SECConnector
from sources.adzuna_connector import AdzunaConnector
from detection.signal_detector import SignalDetector
from resolution.company_resolver import CompanyResolver
from scoring.scorer import CompanyScorer
from utils.cache import DocumentCache


class SignalScanner:
    """Main scanner orchestrator"""
    
    def __init__(self):
        self.job_connector = JobConnector()
        self.adzuna_connector = AdzunaConnector()
        self.sec_connector = SECConnector()
        self.detector = SignalDetector()
        self.resolver = CompanyResolver()
        self.scorer = CompanyScorer()
        self.cache = DocumentCache()
        
        # In-memory storage (use DB for production)
        self.results: List[CompanyResult] = []
        self.logs: List[RunLog] = []
    
    async def run_scan(self, request: ScanRequest) -> Dict:
        """Run a complete scan"""
        start_time = datetime.now()
        run_id = f"scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{str(uuid.uuid4())[:8]}"
        
        log = RunLog(
            timestamp=start_time,
            sources_hit=[],
            documents_fetched=0,
            matches_found=0,
            errors=0,
            llm_tokens_used=0,
            estimated_cost=0.0
        )
        
        try:
            # Step 1: Fetch documents from sources
            documents = []
            
            if "jobs" in request.sources:
                # Primary job source (SerpAPI)
                job_docs = await self.job_connector.fetch(request.query, request.location, request.max_results // 2)
                documents.extend(job_docs)
                log.sources_hit.append("jobs_serpapi")
                
                # Secondary job source (Adzuna)
                adzuna_docs = await self.adzuna_connector.fetch(request.query, request.location, request.max_results // 2)
                documents.extend(adzuna_docs)
                if adzuna_docs:
                    log.sources_hit.append("jobs_adzuna")
            
            if "sec" in request.sources:
                sec_docs = await self.sec_connector.fetch(request.query, limit=20)
                documents.extend(sec_docs)
                log.sources_hit.append("sec")
            
            log.documents_fetched = len(documents)
            
            # Cache documents for reproducibility
            self.cache.save_run(run_id, documents, {
                "query": request.query,
                "location": request.location,
                "sources": request.sources
            })
            
            # Step 2: Detect signals
            matches = await self.detector.detect_signals(documents)
            log.matches_found = len(matches)
            log.llm_tokens_used = self.detector.tokens_used
            log.estimated_cost = (log.llm_tokens_used / 1000) * 0.0015  # GPT-4-mini pricing
            
            # Step 3: Resolve companies
            resolved = await self.resolver.resolve_companies(matches)
            
            # Step 4: Filter by ICP
            filtered = await self.resolver.filter_icp(resolved)
            
            # Step 5: Score and rank
            scored = await self.scorer.score_companies(filtered)
            
            # Step 6: Assign tiers
            self.results = await self.scorer.assign_tiers(scored)
            
            self.logs.append(log)
            
            return {
                "status": "success",
                "run_id": run_id,
                "companies_found": len(self.results),
                "documents_processed": log.documents_fetched,
                "signals_detected": log.matches_found,
                "cost": f"${log.estimated_cost:.4f}",
                "duration_seconds": (datetime.now() - start_time).total_seconds()
            }
            
        except Exception as e:
            log.errors += 1
            self.logs.append(log)
            raise e
    
    async def get_companies(self, tier: Optional[str] = None, limit: int = 100) -> List[CompanyResult]:
        """Get ranked companies"""
        filtered = self.results
        if tier:
            filtered = [c for c in filtered if c.tier == tier]
        return filtered[:limit]
    
    async def get_company_detail(self, domain: str) -> Optional[CompanyResult]:
        """Get company details"""
        for company in self.results:
            if company.domain == domain:
                return company
        return None
    
    async def export_csv(self) -> str:
        """Export results as CSV"""
        import io
        import csv
        
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow([
            "Rank", "Company", "Domain", "Location", "Score", "Tier",
            "Num Signals", "Top Signals", "Matched Modules", "Date Last Seen"
        ])
        
        # Write data
        for company in self.results:
            writer.writerow([
                company.rank,
                company.company,
                company.domain or "",
                company.location or "",
                f"{company.score:.2f}",
                company.tier,
                company.num_signals,
                "; ".join(company.top_signals),
                "; ".join(company.matched_modules),
                company.date_last_seen
            ])
        
        return output.getvalue()
    
    async def get_run_logs(self) -> List[RunLog]:
        """Get run logs"""
        return self.logs
    
    async def get_stats(self) -> Dict:
        """Get statistics"""
        if not self.results:
            return {"total_companies": 0, "by_tier": {}}
        
        tier_counts = defaultdict(int)
        for company in self.results:
            tier_counts[company.tier] += 1
        
        return {
            "total_companies": len(self.results),
            "by_tier": dict(tier_counts),
            "avg_score": sum(c.score for c in self.results) / len(self.results),
            "total_signals": sum(c.num_signals for c in self.results)
        }
