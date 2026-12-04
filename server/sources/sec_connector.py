"""
SEC EDGAR connector - fetches 10-K/10-Q filings
Uses official SEC.gov API (FREE - no authentication required!)
API Documentation: https://www.sec.gov/edgar/sec-api-documentation
"""
from typing import List
import httpx
from core.models import Document
from sources.base_connector import BaseSourceConnector


class SECConnector(BaseSourceConnector):
    """SEC EDGAR filings connector using official free API"""
    
    def __init__(self):
        self.base_url = "https://data.sec.gov/submissions"
        # SEC requires a User-Agent header identifying your application
        self.headers = {
            "User-Agent": "Stockly Signal Radar signal-radar@stockly.com",
            "Accept-Encoding": "gzip, deflate"
        }
    
    async def fetch(self, cik: str = None, company_name: str = None, limit: int = 10) -> List[Document]:
        """
        Fetch SEC filings for a company using official SEC API
        
        Args:
            cik: Company's CIK number (10 digits with leading zeros)
            company_name: Company name (not used yet - requires CIK lookup)
            limit: Max number of filings to return
        
        Returns:
            List of Document objects from SEC filings
            
        Example:
            # Apple's CIK: 0000320193
            docs = await connector.fetch(cik="320193", limit=5)
        """
        documents = []
        
        try:
            if not cik:
                print("⚠️  SEC connector requires CIK number (e.g., '320193' for Apple)")
                print("    CIK lookup by company name not yet implemented")
                return documents
            
            # Format CIK with leading zeros (must be 10 digits)
            formatted_cik = str(cik).zfill(10)
            
            # Fetch company submissions using official SEC API
            url = f"{self.base_url}/CIK{formatted_cik}.json"
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=self.headers, timeout=30.0)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    # Extract recent filings
                    filings = data.get("filings", {}).get("recent", {})
                    forms = filings.get("form", [])
                    accession_numbers = filings.get("accessionNumber", [])
                    filing_dates = filings.get("filingDate", [])
                    primary_docs = filings.get("primaryDocument", [])
                    
                    # Process 10-K and 10-Q forms
                    count = 0
                    for i, form in enumerate(forms):
                        if count >= limit:
                            break
                        
                        # Look for annual (10-K) and quarterly (10-Q) reports
                        if form in ["10-K", "10-Q", "10-K/A", "10-Q/A"]:
                            # Construct filing URL
                            accession = accession_numbers[i].replace("-", "")
                            filing_url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{accession}/{primary_docs[i]}"
                            
                            # Create document
                            # Note: In production, would fetch and parse the actual filing content
                            # For now, just metadata for demonstration
                            doc = Document(
                                id=f"sec_{cik}_{accession_numbers[i]}",
                                source="sec_filing",
                                source_url=filing_url,
                                company_name=data.get("name", "Unknown"),
                                content=f"""SEC {form} Filing
Company: {data.get('name')}
Filing Date: {filing_dates[i]}
Form Type: {form}
Accession Number: {accession_numbers[i]}

[Note: Full filing content parsing not yet implemented. 
In production, would extract MD&A section and risk factors for supply chain signals.]

To detect signals in SEC filings, look for:
- Supply chain disruption mentions
- Inventory write-downs
- Material shortage impacts
- Supplier relationship issues
- ERP system challenges
""",
                                published_at=filing_dates[i],
                                location=data.get("stateOfIncorporation", ""),
                                metadata={
                                    "form_type": form,
                                    "accession_number": accession_numbers[i],
                                    "filing_date": filing_dates[i],
                                    "cik": formatted_cik,
                                    "company_sic": data.get("sicDescription", "")
                                }
                            )
                            documents.append(doc)
                            count += 1
                            
                    print(f"✅ SEC connector fetched {len(documents)} filings for CIK {formatted_cik}")
                
                elif response.status_code == 404:
                    print(f"⚠️  No SEC filings found for CIK {formatted_cik}")
                else:
                    print(f"⚠️  SEC API returned status {response.status_code}")
        
        except httpx.TimeoutException:
            print("❌ SEC API request timed out")
        except Exception as e:
            print(f"❌ SEC connector error: {e}")
        
        return documents
    
    async def search_company_cik(self, company_name: str) -> str:
        """
        Search for a company's CIK by name
        
        Note: This requires parsing SEC's company tickers JSON file
        Available at: https://www.sec.gov/files/company_tickers.json
        
        Not yet implemented - for now, users must provide CIK directly
        """
        # TODO: Implement CIK lookup
        # 1. Fetch https://www.sec.gov/files/company_tickers.json
        # 2. Search for company name (fuzzy match)
        # 3. Return CIK
        return None


# Example CIKs for testing:
# Apple Inc: 0000320193
# Microsoft: 0000789019
# Tesla: 0001318605
# Ford: 0000037996
# General Motors: 0001467858
