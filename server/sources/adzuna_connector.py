"""
Adzuna Job API Connector (Second job source)
"""
import httpx
from typing import List
from sources.base_connector import BaseSourceConnector
from core.models import Document
from core.config import config


class AdzunaConnector(BaseSourceConnector):
    """Fetch job postings via Adzuna API"""
    
    def __init__(self):
        self.app_id = config.adzuna_app_id
        self.app_key = config.adzuna_app_key
        # Map locations to Adzuna country codes
        self.country_map = {
            "united states": "us",
            "california": "us",
            "texas": "us",
            "new york": "us",
            "united kingdom": "gb",
            "uk": "gb",
            "germany": "de",
            "france": "fr",
            "canada": "ca",
            "australia": "au",
            "india": "in",
            "poland": "pl",
            "brazil": "br",
            "mexico": "us",  # Adzuna doesn't have Mexico, use US
            "netherlands": "nl",
            "austria": "at",
            "belgium": "be",
            "switzerland": "ch",
            "italy": "it",
            "new zealand": "nz",
            "singapore": "sg",
            "south africa": "za"
        }
    
    async def fetch(self, query: str, location: str = "United States", limit: int = 50) -> List[Document]:
        """Fetch job postings from Adzuna"""
        documents = []
        
        if not self.app_id or not self.app_key:
            print("⚠️  Adzuna credentials not found, skipping")
            return []
        
        # Determine country code from location
        location_lower = location.lower()
        country_code = self.country_map.get(location_lower, "us")  # Default to US
        
        # Build base URL with country code
        base_url = f"https://api.adzuna.com/v1/api/jobs/{country_code}/search"
        
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                params = {
                    "app_id": self.app_id,
                    "app_key": self.app_key,
                    "what": query,
                    "where": location,
                    "results_per_page": min(limit, 50),
                    "content-type": "application/json"
                }
                
                response = await client.get(f"{base_url}/1", params=params)
                response.raise_for_status()
                data = response.json()
                
                jobs = data.get("results", [])
                
                for job in jobs[:limit]:
                    doc = self._create_document(
                        id=f"adzuna_{job.get('id', '')}",
                        source="job_posting",
                        source_url=job.get("redirect_url", ""),
                        title=job.get("title", ""),
                        content=job.get("description", ""),
                        company_name=job.get("company", {}).get("display_name", ""),
                        location=job.get("location", {}).get("display_name", ""),
                        published_at=job.get("created", "").split("T")[0] if job.get("created") else None,
                        metadata={"category": job.get("category", {}).get("label", "")}
                    )
                    documents.append(doc)
                
                print(f"✓ Fetched {len(documents)} jobs from Adzuna ({country_code.upper()})")
                
        except Exception as e:
            print(f"⚠️  Error fetching from Adzuna ({country_code.upper()}): {e}")
        
        return documents
