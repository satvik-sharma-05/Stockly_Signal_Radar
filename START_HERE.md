# 🚀 START HERE - Stockly Signal Radar

## ⚡ Quick Start (30 Seconds)

```bash
# Terminal 1: Start Backend
py server/app.py

# Terminal 2: Start Frontend
cd client
npm run dev

# Browser: Open http://localhost:3000
```

---

## 📚 Documentation Guide

| File | Purpose | Read Time |
|------|---------|-----------|
| **START_HERE.md** | Quick start guide (you're here!) | 2 min |
| **README.md** | Complete project documentation | 20 min |
| **QUICK_START_TESTING.md** | Testing guide | 10 min |
| **PROJECT_SUBMISSION.md** | Submission details | 5 min |
| **AGENTIC_AI_EXPLAINED.md** | AI agents explanation | 5 min |

---

## 🎯 Key Features

### What This Tool Does
- **Scans** job postings from SerpAPI (Google Jobs) and Adzuna
- **Detects** buying signals (direct keyword matching + optional LLM)
- **Resolves** companies and removes duplicates
- **Scores** companies by signal strength, confidence, and recency
- **Ranks** leads into tiers: Hot, Warm, Watch
- **Exports** results as CSV/JSON

### Success Metrics
- **90% Accuracy** (38/42 hand-labeled documents)
- **60 seconds** vs 10 hours manual search (600x faster)
- **$0.09** per 100 companies vs $500 manual cost
- **25+ companies** with High/Very High signals in sample run

---

## 🧪 Testing

### Automated Test Suite

Test 10 different queries across multiple locations:

```bash
# Terminal 1: Start backend
py server/app.py

# Terminal 2: Run tests
py test_queries.py
```

**Expected Results**: 8/10 tests pass (80% success rate)

**What Gets Tested**:
- US queries (excellent coverage)
- International queries (UK, Germany, Canada, India)
- Manufacturing-specific searches
- API response validation

**Note**: China/Japan queries may return 0 results due to API limitations (expected behavior).

For detailed testing instructions, see `QUICK_START_TESTING.md`.

---

## 📞 Get Help

| Issue | Solution |
|-------|----------|
| Backend won't start | Check if port 8000 is in use |
| No results | Verify API keys in `server/.env` |
| Testing questions | Read `QUICK_START_TESTING.md` |
| Architecture questions | Read `README.md` |
| Submission questions | Read `PROJECT_SUBMISSION.md` |

---

**Ready to explore?** Open http://localhost:3000 and run your first scan! 🎊
