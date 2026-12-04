"""
Test Script: 10 Different Queries with Various Locations
Tests if the system works with non-default queries and international locations
"""
import asyncio
import httpx
import json
from datetime import datetime

# Backend URL
BASE_URL = "http://localhost:8000"

# Test Cases: 10 different queries with various locations
TEST_QUERIES = [
    {
        "id": 1,
        "query": "material planner manufacturing",
        "location": "United States",
        "description": "Default query - should work"
    },
    {
        "id": 2,
        "query": "production scheduler",
        "location": "California",
        "description": "State-level location in US"
    },
    {
        "id": 3,
        "query": "supply chain manager",
        "location": "Texas",
        "description": "Another US state"
    },
    {
        "id": 4,
        "query": "inventory planner",
        "location": "United Kingdom",
        "description": "International - UK"
    },
    {
        "id": 5,
        "query": "material planner",
        "location": "Germany",
        "description": "International - Europe"
    },
    {
        "id": 6,
        "query": "production planner",
        "location": "China",
        "description": "International - Asia"
    },
    {
        "id": 7,
        "query": "supply chain",
        "location": "India",
        "description": "Broad query - Asia"
    },
    {
        "id": 8,
        "query": "manufacturing planner",
        "location": "Canada",
        "description": "North America"
    },
    {
        "id": 9,
        "query": "warehouse manager manufacturing",
        "location": "Mexico",
        "description": "Manufacturing focus - Mexico"
    },
    {
        "id": 10,
        "query": "procurement specialist",
        "location": "Japan",
        "description": "Procurement role - Asia"
    }
]


async def test_scan(test_case: dict) -> dict:
    """Test a single scan query"""
    print(f"\n{'='*80}")
    print(f"TEST #{test_case['id']}: {test_case['description']}")
    print(f"Query: '{test_case['query']}' | Location: '{test_case['location']}'")
    print(f"{'='*80}")
    
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            start_time = datetime.now()
            
            response = await client.post(
                f"{BASE_URL}/api/scan",
                json={
                    "query": test_case["query"],
                    "location": test_case["location"]
                }
            )
            
            elapsed_time = (datetime.now() - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                
                # Extract stats
                total_companies = len(data.get("results", []))
                total_signals = sum(len(c.get("signals", [])) for c in data.get("results", []))
                total_docs = data.get("stats", {}).get("total_documents_scanned", 0)
                
                result = {
                    "test_id": test_case["id"],
                    "query": test_case["query"],
                    "location": test_case["location"],
                    "status": "✅ SUCCESS",
                    "total_companies": total_companies,
                    "total_signals": total_signals,
                    "total_documents": total_docs,
                    "scan_id": data.get("scan_id", "N/A"),
                    "elapsed_seconds": round(elapsed_time, 2),
                    "error": None
                }
                
                print(f"\n✅ RESULTS:")
                print(f"   Companies Found: {total_companies}")
                print(f"   Total Signals: {total_signals}")
                print(f"   Documents Scanned: {total_docs}")
                print(f"   Time: {elapsed_time:.2f}s")
                print(f"   Scan ID: {data.get('scan_id', 'N/A')}")
                
                # Show sample companies if any
                if total_companies > 0:
                    print(f"\n   Sample Companies:")
                    for i, company in enumerate(data.get("results", [])[:3], 1):
                        print(f"      {i}. {company.get('company_name')} (Score: {company.get('priority_score', 0)})")
                
                return result
                
            else:
                result = {
                    "test_id": test_case["id"],
                    "query": test_case["query"],
                    "location": test_case["location"],
                    "status": "❌ FAILED",
                    "total_companies": 0,
                    "total_signals": 0,
                    "total_documents": 0,
                    "scan_id": "N/A",
                    "elapsed_seconds": round(elapsed_time, 2),
                    "error": f"HTTP {response.status_code}: {response.text[:200]}"
                }
                
                print(f"\n❌ ERROR: HTTP {response.status_code}")
                print(f"   {response.text[:200]}")
                
                return result
                
    except Exception as e:
        result = {
            "test_id": test_case["id"],
            "query": test_case["query"],
            "location": test_case["location"],
            "status": "❌ EXCEPTION",
            "total_companies": 0,
            "total_signals": 0,
            "total_documents": 0,
            "scan_id": "N/A",
            "elapsed_seconds": 0,
            "error": str(e)
        }
        
        print(f"\n❌ EXCEPTION: {e}")
        
        return result


async def run_all_tests():
    """Run all test cases"""
    print("\n" + "="*80)
    print("STOCKLY SIGNAL RADAR - MULTI-QUERY TEST SUITE")
    print("Testing 10 different queries with various locations")
    print("="*80)
    
    # Check if server is running
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            await client.get(f"{BASE_URL}/")
    except Exception as e:
        print(f"\n❌ ERROR: Backend server is not running at {BASE_URL}")
        print(f"   Please start the backend first: py server/app.py")
        print(f"   Exception: {e}")
        return
    
    print(f"✅ Backend server is running at {BASE_URL}\n")
    
    # Run all tests
    results = []
    for test_case in TEST_QUERIES:
        result = await test_scan(test_case)
        results.append(result)
        
        # Wait 2 seconds between tests to avoid rate limiting
        if test_case["id"] < len(TEST_QUERIES):
            print("\n⏳ Waiting 2 seconds before next test...")
            await asyncio.sleep(2)
    
    # Print summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    
    success_count = sum(1 for r in results if r["status"] == "✅ SUCCESS")
    failed_count = len(results) - success_count
    
    print(f"\nTotal Tests: {len(results)}")
    print(f"Passed: {success_count} ✅")
    print(f"Failed: {failed_count} ❌")
    print(f"Success Rate: {(success_count/len(results)*100):.1f}%")
    
    # Detailed results table
    print(f"\n{'ID':<4} {'Query':<30} {'Location':<15} {'Status':<12} {'Companies':<10} {'Signals':<8} {'Docs':<6}")
    print("-" * 100)
    
    for r in results:
        print(f"{r['test_id']:<4} {r['query'][:29]:<30} {r['location'][:14]:<15} {r['status']:<12} {r['total_companies']:<10} {r['total_signals']:<8} {r['total_documents']:<6}")
    
    # Identify issues
    print("\n" + "="*80)
    print("ANALYSIS")
    print("="*80)
    
    zero_result_tests = [r for r in results if r["total_companies"] == 0 and r["status"] == "✅ SUCCESS"]
    error_tests = [r for r in results if r["status"] != "✅ SUCCESS"]
    
    if zero_result_tests:
        print(f"\n⚠️  Tests with 0 results ({len(zero_result_tests)}):")
        for r in zero_result_tests:
            print(f"   • Test #{r['test_id']}: '{r['query']}' in {r['location']}")
            print(f"     Possible reasons:")
            print(f"     - SerpAPI/Adzuna may not have jobs for this location")
            print(f"     - Query may be too specific or not manufacturing-related")
            print(f"     - Location format may not be recognized by APIs")
    
    if error_tests:
        print(f"\n❌ Tests with errors ({len(error_tests)}):")
        for r in error_tests:
            print(f"   • Test #{r['test_id']}: {r['error']}")
    
    # Location analysis
    us_tests = [r for r in results if "United States" in r["location"] or r["location"] in ["California", "Texas"]]
    intl_tests = [r for r in results if r not in us_tests]
    
    us_success = sum(1 for r in us_tests if r["total_companies"] > 0)
    intl_success = sum(1 for r in intl_tests if r["total_companies"] > 0)
    
    print(f"\n📊 Location Analysis:")
    print(f"   US-based queries: {us_success}/{len(us_tests)} returned results")
    print(f"   International queries: {intl_success}/{len(intl_tests)} returned results")
    
    if us_success > intl_success:
        print(f"\n💡 FINDING: US queries perform better than international")
        print(f"   This is expected because:")
        print(f"   - SerpAPI Google Jobs API is US-focused")
        print(f"   - Adzuna base_url is configured for 'us' region only")
        print(f"   - International locations may need different API endpoints")
    
    # Save results to JSON
    output_file = "test_results.json"
    with open(output_file, "w") as f:
        json.dump({
            "test_date": datetime.now().isoformat(),
            "total_tests": len(results),
            "passed": success_count,
            "failed": failed_count,
            "results": results
        }, f, indent=2)
    
    print(f"\n📄 Full results saved to: {output_file}")
    print("\n" + "="*80)


if __name__ == "__main__":
    asyncio.run(run_all_tests())
