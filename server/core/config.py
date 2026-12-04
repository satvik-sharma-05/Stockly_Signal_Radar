"""
Configuration loader for Signal Radar
"""
import yaml
import os
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Central configuration"""
    
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY") or os.getenv("GROQ_API_KEY")
        self.serpapi_key = os.getenv("SERPAPI_KEY")
        self.adzuna_app_id = os.getenv("ADZUNA_APP_ID")
        self.adzuna_app_key = os.getenv("ADZUNA_APP_KEY")
        self.use_groq = bool(os.getenv("GROQ_API_KEY") and not os.getenv("OPENAI_API_KEY"))
        
        # Load signals
        self.signals = self._load_signals()
        self.icp_filters = self._load_icp_filters()
    
    def _load_signals(self) -> List[Dict]:
        """Load signals from YAML"""
        config_path = os.path.join(os.path.dirname(__file__), "..", "config", "signals.yaml")
        with open(config_path, "r") as f:
            data = yaml.safe_load(f)
        return data.get("signals", [])
    
    def _load_icp_filters(self) -> Dict:
        """Load ICP filters from YAML"""
        config_path = os.path.join(os.path.dirname(__file__), "..", "config", "signals.yaml")
        with open(config_path, "r") as f:
            data = yaml.safe_load(f)
        return data.get("icp_filters", {})
    
    def get_signal_by_id(self, signal_id: str) -> Dict:
        """Get signal config by ID"""
        for signal in self.signals:
            if signal["id"] == signal_id:
                return signal
        return None


config = Config()
