"""
Job posting connector (SerpAPI Google Jobs)
"""
import httpx
from typing import List
from sources.base_connector import BaseSourceConnector
from core.models import Document
from core.config import config


class JobConnector(BaseSourceConnector):
    """Fetch job postings via SerpAPI"""
    
    def __init__(self):
        self.api_key = config.serpapi_key
        self.base_url = "https://serpapi.com/search.json"
    
    async def fetch(self, query: str, location: str = "United States", limit: int = 50) -> List[Document]:
        """Fetch job postings"""
        documents = []
        
        if not self.api_key:
            print("❌ ERROR: SerpAPI key not found in .env file")
            print("    Please add SERPAPI_KEY to server/.env")
            return []
        
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                params = {
                    "engine": "google_jobs",
                    "q": query,
                    "location": location,
                    "api_key": self.api_key,
                    "num": min(limit, 50)
                }
                
                response = await client.get(self.base_url, params=params)
                response.raise_for_status()
                data = response.json()
                
                jobs = data.get("jobs_results", [])
                
                print(f"\n📊 SerpAPI Response Summary:")
                print(f"   Total jobs returned: {len(jobs)}")
                if jobs:
                    sample_job = jobs[0]
                    print(f"   Sample job fields available:")
                    print(f"   - title: {sample_job.get('title', 'N/A')[:50]}")
                    print(f"   - company: {sample_job.get('company_name', 'N/A')}")
                    print(f"   - share_url: {sample_job.get('share_url', 'N/A')[:80]}")
                    print(f"   - link: {sample_job.get('link', 'N/A')[:80]}")
                    if 'related_links' in sample_job:
                        print(f"   - related_links: {len(sample_job.get('related_links', []))} links")
                
                for job in jobs[:limit]:
                    # Extract the best available URL
                    source_url = (
                        job.get("related_links", [{}])[0].get("link") or  # Try related links first
                        job.get("share_url") or  # Then share URL
                        job.get("link") or  # Then direct link
                        f"https://www.google.com/search?q={job.get('title', '').replace(' ', '+')}+{job.get('company_name', '').replace(' ', '+')}"  # Fallback to Google search
                    )
                    
                    doc = self._create_document(
                        id=f"job_{job.get('job_id', '')}",
                        source="job_posting",
                        source_url=source_url,
                        title=job.get("title", ""),
                        content=job.get("description", ""),
                        company_name=job.get("company_name", ""),
                        location=job.get("location", ""),
                        published_at=job.get("detected_extensions", {}).get("posted_at"),
                        metadata={
                            "via": job.get("via", ""),
                            "job_id": job.get("job_id", "")
                        }
                    )
                    documents.append(doc)
                
                print(f"✓ Fetched {len(documents)} job postings from SerpAPI")
                if documents:
                    print(f"  Sample URL: {documents[0].source_url}")
                
        except Exception as e:
            print(f"❌ Error fetching jobs: {e}")
            print(f"    Check your SERPAPI_KEY in server/.env")
            return []
        
        return documents
    
    # NO MOCK DATA - Use real APIs only
