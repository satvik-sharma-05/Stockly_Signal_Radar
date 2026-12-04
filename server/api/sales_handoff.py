"""
Sales handoff generator - buyer persona and outreach angle
"""
from typing import Dict, List
from core.models import CompanyResult, SignalMatch


class SalesHandoff:
    """Generate sales-ready information"""
    
    def generate_handoff(self, company: CompanyResult) -> Dict:
        """Generate sales handoff for a company"""
        
        # Determine buyer persona
        persona = self._identify_buyer_persona(company.signals)
        
        # Generate outreach angle
        outreach_angle = self._create_outreach_angle(company.signals)
        
        # Pain points summary
        pain_points = self._extract_pain_points(company.signals)
        
        # Recommended Stockly modules
        modules = self._prioritize_modules(company.matched_modules, company.signals)
        
        return {
            "company": company.company,
            "domain": company.domain,
            "buyer_persona": persona,
            "outreach_angle": outreach_angle,
            "pain_points": pain_points,
            "recommended_modules": modules,
            "tier": company.tier,
            "score": company.score,
            "top_evidence": self._get_top_evidence(company.signals)
        }
    
    def _identify_buyer_persona(self, signals: List[SignalMatch]) -> str:
        """Identify likely buyer persona"""
        signal_ids = [s.signal_id for s in signals]
        
        # VP/Director level signals
        strategic_signals = ["inventory_reduction_mandate", "erp_modernization", "pfep_kanban"]
        if any(s in signal_ids for s in strategic_signals):
            return "VP Supply Chain / Director of Operations"
        
        # Manager level signals
        operational_signals = ["manual_shortage_reports", "emergency_purchases", "schedule_revisions"]
        if any(s in signal_ids for s in operational_signals):
            return "Materials Manager / Supply Chain Manager"
        
        # Planner level signals
        tactical_signals = ["supplier_delays_investigation", "date_discrepancies"]
        if any(s in signal_ids for s in tactical_signals):
            return "Plant Manager / Materials Manager"
        
        return "Supply Chain / Operations Leader"
    
    def _create_outreach_angle(self, signals: List[SignalMatch]) -> str:
        """Create personalized outreach angle"""
        if not signals:
            return "Stockly helps manufacturers optimize inventory and eliminate manual planning."
        
        # Use highest-strength signal
        top_signal = max(signals, key=lambda s: self._signal_weight(s.signal_id))
        
        angles = {
            "manual_shortage_reports": f"Saw you're hiring someone to handle daily shortage reports. We help teams replace those manual reports with live shortage alerts and automated resolution.",
            
            "emergency_purchases": f"Noticed you're dealing with expediting and emergency purchases. Stockly helps manufacturers reduce expediting costs by 60% with predictive shortage detection.",
            
            "inventory_reduction_mandate": f"I see you're working to reduce inventory while maintaining service levels. Stockly's AI planning has helped manufacturers cut inventory 20-30% without impacting on-time delivery.",
            
            "pfep_kanban": f"Noticed you're implementing Kanban and PFEP. Stockly integrates with those systems to automatically calculate replenishment parameters and adjust them as conditions change.",
            
            "supplier_delays_investigation": f"Saw you're hiring someone to chase supplier delays and their impact. Stockly automatically tracks supplier performance and shows order impact in real-time.",
            
            "material_shortages": f"I see material shortages are disrupting your production. Stockly's predictive engine spots shortages 2-4 weeks earlier than traditional MRP.",
            
            "safety_stock_review": f"Noticed you're reviewing safety stock and lead times. Stockly continuously optimizes these parameters using AI instead of periodic manual reviews.",
            
            "hiring_difficulty": f"I see you've been hiring planners. Many of our customers reduce planning headcount needs by 30-50% by automating the daily firefighting.",
        }
        
        return angles.get(top_signal.signal_id, 
                         f"Noticed you're experiencing {top_signal.signal_name.lower()}. Stockly helps manufacturers automate inventory planning and eliminate manual processes.")
    
    def _extract_pain_points(self, signals: List[SignalMatch]) -> List[str]:
        """Extract key pain points"""
        pain_points = []
        seen = set()
        
        for signal in signals:
            pain = self._map_signal_to_pain(signal.signal_id)
            if pain and pain not in seen:
                pain_points.append(pain)
                seen.add(pain)
        
        return pain_points[:3]  # Top 3
    
    def _map_signal_to_pain(self, signal_id: str) -> str:
        """Map signal to business pain"""
        pain_map = {
            "manual_shortage_reports": "Daily manual firefighting",
            "emergency_purchases": "High expediting costs",
            "material_shortages": "Production disruptions",
            "inventory_reduction_mandate": "Excess inventory tying up cash",
            "supplier_delays_investigation": "Lack of supplier visibility",
            "pfep_kanban": "Manual replenishment calculations",
            "safety_stock_review": "Static planning parameters",
            "schedule_revisions": "Planning instability",
        }
        return pain_map.get(signal_id)
    
    def _prioritize_modules(self, modules: List[str], signals: List[SignalMatch]) -> List[str]:
        """Prioritize Stockly modules by relevance"""
        module_scores = {}
        
        for signal in signals:
            weight = self._signal_weight(signal.signal_id)
            for module in signal.stockly_alignment:
                module_scores[module] = module_scores.get(module, 0) + weight * signal.confidence
        
        # Sort by score
        sorted_modules = sorted(module_scores.items(), key=lambda x: x[1], reverse=True)
        return [m[0] for m in sorted_modules]
    
    def _get_top_evidence(self, signals: List[SignalMatch]) -> List[Dict]:
        """Get top 3 pieces of evidence"""
        sorted_signals = sorted(signals, 
                               key=lambda s: self._signal_weight(s.signal_id) * s.confidence, 
                               reverse=True)
        
        return [
            {
                "signal": s.signal_name,
                "quote": s.evidence_quote,
                "source_url": s.source_url
            }
            for s in sorted_signals[:3]
        ]
    
    def _signal_weight(self, signal_id: str) -> float:
        """Get signal weight"""
        from core.config import config
        for signal in config.signals:
            if signal["id"] == signal_id:
                return signal["weight"]
        return 1.0
