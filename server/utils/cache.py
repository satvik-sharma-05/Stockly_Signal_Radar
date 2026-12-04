"""
Document caching for reproducibility
"""
import json
import os
from typing import List, Dict
from datetime import datetime
from core.models import Document


class DocumentCache:
    """Cache documents for reproducibility"""
    
    def __init__(self, cache_dir: str = "cache"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
    
    def save_run(self, run_id: str, documents: List[Document], metadata: Dict):
        """Save a scan run"""
        run_data = {
            "run_id": run_id,
            "timestamp": datetime.now().isoformat(),
            "metadata": metadata,
            "documents": [doc.dict() for doc in documents]
        }
        
        filepath = os.path.join(self.cache_dir, f"{run_id}.json")
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(run_data, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Cached {len(documents)} documents to {filepath}")
    
    def load_run(self, run_id: str) -> List[Document]:
        """Load cached documents from a run"""
        filepath = os.path.join(self.cache_dir, f"{run_id}.json")
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Run {run_id} not found in cache")
        
        with open(filepath, "r", encoding="utf-8") as f:
            run_data = json.load(f)
        
        documents = [Document(**doc) for doc in run_data["documents"]]
        print(f"✓ Loaded {len(documents)} cached documents from {run_id}")
        
        return documents
    
    def list_runs(self) -> List[str]:
        """List all cached runs"""
        files = [f.replace(".json", "") for f in os.listdir(self.cache_dir) if f.endswith(".json")]
        return sorted(files, reverse=True)
