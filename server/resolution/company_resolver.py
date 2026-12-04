"""
Company resolution and ICP filtering
"""
from typing import List, Dict
from collections import defaultdict
from core.models import SignalMatch
from core.config import config


class CompanyResolver:
    """Resolve and deduplicate companies"""
    
    async def resolve_companies(self, matches: List[SignalMatch]) -> Dict[str, List[SignalMatch]]:
        """Group matches by company"""
        company_map = defaultdict(list)
        
        for match in matches:
            # Normalize company name
            normalized = self._normalize_name(match.company)
            
            # Use domain as key if available
            key = match.domain or normalized
            company_map[key].append(match)
        
        return dict(company_map)
    
    async def filter_icp(self, company_map: Dict[str, List[SignalMatch]]) -> Dict[str, List[SignalMatch]]:
        """Filter to ICP (simplified version)"""
        filtered = {}
        
        for key, matches in company_map.items():
            # Basic filtering
            company_name = matches[0].company
            
            # Skip staffing agencies
            if self._is_staffing_agency(company_name):
                continue
            
            # Check if manufacturing (simplified - just check name)
            if self._is_manufacturing(company_name):
                filtered[key] = matches
        
        return filtered
    
    def _normalize_name(self, name: str) -> str:
        """Normalize company name"""
        normalized = name.lower()
        
        # Remove common suffixes
        suffixes = [" inc", " llc", " corp", " corporation", " ltd", " limited", " co"]
        for suffix in suffixes:
            normalized = normalized.replace(suffix, "")
        
        return normalized.strip()
    
    def _is_staffing_agency(self, name: str) -> bool:
        """Check if staffing agency"""
        keywords = ["staffing", "recruiting", "talent", "personnel"]
        name_lower = name.lower()
        return any(kw in name_lower for kw in keywords)
    
    def _is_manufacturing(self, name: str) -> bool:
        """Simple manufacturing check"""
        keywords = ["manufacturing", "mfg", "industries", "precision", "production", "assembly", "fabrication"]
        name_lower = name.lower()
        return any(kw in name_lower for kw in keywords) or True  # Permissive for demo
