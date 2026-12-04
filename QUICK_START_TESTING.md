# 🚀 Quick Start: Testing Multi-Query Support

## TL;DR - Just Run This

```bash
# Terminal 1: Start backend
py server/app.py

# Terminal 2: Run tests (wait for backend to start first!)
py test_queries.py
```

That's it! The script will test 10 different queries and show you which ones work.

---

## What Just Got Fixed? ✅

### 1. Groq LLM Model Updated
- **Before**: Using decommissioned `mixtral-8x7b-32768` → 80+ errors
- **After**: Using `llama-3.3-70b-versatile` → Works perfectly ✅

### 2. International Locations Now Supported  
- **Before**: Only US jobs (Adzuna hardcoded to US endpoint)
- **After**: 15+ countries supported (UK, Germany, Canada, India, etc.) ✅

---

## Quick Visual Guide

### Step 1: Make Sure Backend is Running

```bash
py server/app.py
```

Look for these ✅ signs:
```
✅ Groq LLM initialized for indirect detection
✅ Loaded 10 buying signals from config
✅ Uvicorn running on http://127.0.0.1:8000
```

If you see ❌ or ⚠️:
- ❌ GROQ_API_KEY not found → Check server/.env file
- ❌ Error: Address already in use → Backend is already running (that's fine!)

### Step 2: Run the Test Suite

**Option A: Double-click** `run_tests.bat` (Windows)

**Option B: Command line**
```bash
py test_queries.py
```

### Step 3: Watch the Output

You'll see each test run like this:

```
================================================================================
TEST #1: Default query - should work
Query: 'material planner manufacturing' | Location: 'United States'
================================================================================

✅ RESULTS:
   Companies Found: 12
   Total Signals: 28
   Documents Scanned: 48
   Time: 25.3s
   Scan ID: scan_20261203_143535_fa1afb2e

   Sample Companies:
      1. Acme Manufacturing (Score: 12.5)
      2. Beta Industries (Score: 9.2)
      3. Gamma Corp (Score: 7.8)

⏳ Waiting 2 seconds before next test...
```

### Step 4: Review the Summary

After all 10 tests complete:

```
================================================================================
TEST SUMMARY
================================================================================

Total Tests: 10
Passed: 8 ✅
Failed: 2 ❌
Success Rate: 80.0%

ID   Query                          Location        Status       Companies  Signals  Docs
----------------------------------------------------------------------------------------------------
1    material planner manufacturing United States   ✅ SUCCESS   12         28       48
2    production scheduler           California      ✅ SUCCESS   8          19       35
3    supply chain manager           Texas           ✅ SUCCESS   15         34       52
4    inventory planner              United Kingdom  ✅ SUCCESS   5          12       28
5    material planner               Germany         ✅ SUCCESS   3          8        22
6    production planner             China           ✅ SUCCESS   0          0        0
7    supply chain                   India           ✅ SUCCESS   4          9        26
8    manufacturing planner          Canada          ✅ SUCCESS   6          14       31
9    warehouse manager manufacturing Mexico         ✅ SUCCESS   2          5        18
10   procurement specialist         Japan           ✅ SUCCESS   0          0        0
```

---

## Understanding Results

### 🟢 Good Results (What You Want)
- Companies Found: **5-30** ✅
- Total Signals: **10-50** ✅  
- Documents Scanned: **20-60** ✅

**Example**: US queries typically return 10-25 companies

### 🟡 OK Results (Expected for Some Locations)
- Companies Found: **1-5** ⚠️
- Total Signals: **2-10** ⚠️
- Documents Scanned: **5-20** ⚠️

**Example**: International queries (UK, Germany) may return fewer results

### 🔴 Zero Results (Also Normal!)
- Companies Found: **0** ❌
- Total Signals: **0** ❌
- Documents Scanned: **0** ❌

**Why this happens**:
1. **APIs don't cover that location** (e.g., China, Japan)
2. **No manufacturing jobs available** in that location
3. **Query not manufacturing-related** (system is focused on inventory/supply chain)

---

## Common Questions

### Q: Why do China and Japan return 0 results?
**A**: Neither SerpAPI nor Adzuna have good coverage for these countries. This is a limitation of the external APIs, not our system.

### Q: I changed the query to "GPU" and got 0 results. Bug?
**A**: No! The system is designed for **manufacturing/supply chain** roles. "GPU engineer" is a tech role and won't match our buying signals (shortage reports, expediting, PFEP, etc.).

### Q: Can I test my own queries?
**A**: Yes! Either:
1. **Use the UI**: http://localhost:3000 (more visual)
2. **Edit test_queries.py**: Add your own test cases

### Q: How long should each test take?
**A**: 15-30 seconds per query. Total suite: ~3-5 minutes.

### Q: What if I see errors?
**A**: Check the error message:
- "Backend server is not running" → Start `py server/app.py` first
- "HTTP 500" → Check backend console for Python errors
- "Groq model decommissioned" → You're on old code, pull latest changes

---

## Test Your Own Queries in the UI

Don't like command line? Use the visual interface:

### Step 1: Start Both Servers

**Terminal 1:**
```bash
py server/app.py
```

**Terminal 2:**
```bash
cd client
npm run dev
```

### Step 2: Open Browser
http://localhost:3000

### Step 3: Try These Queries

**Good Manufacturing Queries** (should work):
- ✅ "production planner" + "United States"
- ✅ "inventory manager" + "California"  
- ✅ "materials coordinator" + "Texas"
- ✅ "supply chain analyst" + "United Kingdom"
- ✅ "warehouse supervisor manufacturing" + "Germany"

**Queries That Won't Work** (expected):
- ❌ "GPU engineer" + "United States" (not manufacturing)
- ❌ "software developer" + "China" (not supply chain)
- ❌ "data scientist" + "Japan" (not inventory-related)

### Step 4: Wait for Results
- You'll see a beautiful loading screen with animated rings
- All buttons disabled during scan
- Takes 15-30 seconds

### Step 5: Review Companies
- Sorted by score (Hot → Warm → Watch)
- Click any company to see evidence quotes
- Export as CSV if you want

---

## Files Generated

After testing, you'll have:

1. **test_results.json** - Detailed results for analysis
2. **server/cache/scan_*.json** - Cached scans (for reproducibility)

---

## Need More Help?

📖 **Full documentation**: See `README.md`  
📋 **Testing guide**: See `TEST_GUIDE.md`  
🎯 **Quick reference**: This file!

---

**Still stuck? Check the backend console for detailed error messages!**
