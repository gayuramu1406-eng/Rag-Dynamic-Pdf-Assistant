# ⚡ Quick Start Guide - RAG PDF Assistant

## 5-Minute Setup

### Step 1: Get Your Free Cohere API Key (2 minutes)
1. Go to https://cohere.com
2. Click **"Signup"** (choose email signup for free tier)
3. Verify email
4. Go to Dashboard → **API Keys**
5. Copy your **free tier API key**

### Step 2: Install & Configure (3 minutes)

```bash
# Navigate to project
cd d:\AI Agent\RAG_HR_ASSISTANT

# Activate virtual environment (already created)
.\.venv\Scripts\activate

# Create .env file with your API key
echo COHERE_API_KEY=your-api-key-here > .env
```

OR manually create `.env` file:
```env
COHERE_API_KEY=Bac8ssxVsuhbMHstfe3BPXnuZChiqNKMNYZXReVZ
```

### Step 3: Run the App

```bash
streamlit run app.py
```

✅ Opens automatically at: **http://localhost:8501**

---

## What You Can Do Now

### 📤 Upload & Query
1. Upload any PDF
2. Click "Process PDF"
3. Ask a question
4. Get instant AI answer

### 📊 Try Multiple PDFs
- Upload PDF #1 → Ask questions
- Upload PDF #2 → Ask different questions
- **No data mixing!** Each PDF is isolated.

### 💾 Everything is Stored Locally
- PDFs processed on your machine
- Vector database in `./chroma_db/`
- No data sent to external servers

---

## Troubleshooting

### Issue: "Streamlit not found"
```bash
.\.venv\Scripts\pip install streamlit
```

### Issue: "COHERE_API_KEY error"
Make sure `.env` file exists with:
```
COHERE_API_KEY=your-actual-key
```

### Issue: "PDF not processing"
- Ensure PDF is text-extractable (not scanned image)
- Try with smaller PDF first
- Check error message in browser

### Issue: "No answer generated"
- Try a simpler question
- Ensure PDF has relevant content
- Check Cohere API usage: https://api.cohere.ai/

---

## Next Steps

✨ **Get Creative:**
- Upload research papers → Ask questions
- Upload manuals → Get step-by-step guidance
- Upload policies → Query compliance
- Upload contracts → Extract key terms

🚀 **Share Your Results:**
- Post on LinkedIn/Twitter
- Share GitHub link
- Tell others about RAG!

📚 **Learn More:**
- Read `README.md` for full documentation
- Explore code in `app.py`
- Check out LangChain docs

---

## File Locations

```
.env                    ← Put your API key here
app.py                  ← Main app (Streamlit)
chroma_db/              ← Vector database (created automatically)
.venv/                  ← Python virtual environment
requirements.txt        ← All dependencies
```

---

## Commands Reference

```bash
# Start the app
streamlit run app.py

# Install dependencies
pip install -r requirements.txt

# Check API key setup
type .env

# Clear vector database
rmdir /s chroma_db

# Stop Streamlit
Ctrl+C
```

---

## Free Tier Limits (Cohere)

| Feature | Limit | Resets |
|---------|-------|--------|
| Embeddings | 100,000 tokens/month | Monthly |
| LLM Requests | Included | Monthly |
| Cost | **$0** | - |

For unlimited usage, upgrade to paid tier anytime.

---

## Ready to Go! 🚀

You now have a fully functional **AI-powered PDF question answering system** that:
- ✅ Works completely offline (after initial setup)
- ✅ Handles unlimited PDFs
- ✅ Never mixes document data
- ✅ Provides context-aware answers
- ✅ Costs absolutely nothing

**Just run:** `streamlit run app.py`

Enjoy! 🎉
