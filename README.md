# 📄 RAG PDF Assistant - Dynamic PDF Querying System

## 🎯 Overview

A **Retrieval-Augmented Generation (RAG)** web application that allows users to upload any PDF document and ask questions to get AI-powered, context-aware answers. Built with **Streamlit**, **LangChain**, **Cohere AI**, and **ChromaDB**.

### Key Feature: Dynamic Chroma DB
- ✅ **Isolated Collections**: Each PDF upload gets a unique UUID namespace
- ✅ **No Data Mixing**: Multiple PDFs can coexist without chunk conflicts
- ✅ **Session-Based**: Users can upload different documents repeatedly
- ✅ **Session-Persistent**: All PDFs stored in local ChromaDB

---

## 🚀 Features

✨ **PDF Upload & Processing**
- Upload any PDF file
- Automatic text extraction using PyPDF
- Smart chunking (900 characters, 150 character overlap)
- Cohere embeddings (free tier)

✨ **Dynamic Vector Storage**
- ChromaDB with UUID-based namespaces
- Automatic collection isolation per PDF
- Local persistent storage (`./chroma_db/`)

✨ **Intelligent Question Answering**
- Natural language query processing
- Context-aware answer generation using Cohere LLM
- Error handling & feedback messages
- Results filtering if no relevant chunks found

✨ **User-Friendly Interface**
- Simple Streamlit web UI
- Real-time processing with spinners
- Success/error messages
- Mobile-responsive

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Framework** | Streamlit | Web UI & frontend |
| **LLM** | Cohere (free tier) | Question answering |
| **Embeddings** | Cohere Embeddings | Text vectorization |
| **Vector DB** | ChromaDB | Vector storage & retrieval |
| **PDF Processing** | PyPDF | Document text extraction |
| **Orchestration** | LangChain | Component integration |
| **Runtime** | Python 3.13 | Execution environment |

---

## 📦 Project Structure

```
RAG_HR_ASSISTANT/
├── app.py                  # Streamlit web application (MAIN)
├── vectorstore.py          # ChromaDB vector storage operations
├── llm.py                  # Cohere LLM integration
├── embedder.py             # Embedding generation (legacy)
├── pdfreader.py            # PDF text extraction
├── chunker.py              # Text chunking logic
├── dataprocessor.py        # Batch PDF processing script
├── QueryProcessor.py       # CLI query interface
├── requirements.txt        # Python dependencies
├── .env                    # API keys (not in git)
├── .gitignore              # Git ignore rules
├── chroma_db/              # Vector database (created on first run)
└── resources/              # Sample files (HRPolicy.pdf)
```

---

## 🔧 Installation & Setup

### Prerequisites
- Python 3.10+
- Virtual environment (recommended)
- Cohere API key (free at https://cohere.com)

### Step 1: Clone & Navigate
```bash
cd d:\AI Agent\RAG_HR_ASSISTANT
```

### Step 2: Create Virtual Environment
```bash
python -m venv .venv
.\.venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables
Create `.env` file in the project root:
```env
OPENAI_API_KEY='your-openai-key'  # Optional
COHERE_API_KEY='your-cohere-api-key'
```

Get your free Cohere API key: https://cohere.com/

### Step 5: Run the Application
```bash
streamlit run app.py
```

The app will open at **http://localhost:8501**

---

## 📖 Usage

### Web Interface (Recommended)

1. **Start the app**: `streamlit run app.py`
2. **Upload PDF**: Click file uploader and select a PDF
3. **Process**: Click "Process PDF" button
4. **Ask Questions**: Enter your question and click "Get Answer"
5. **View Results**: Answer appears below with relevant context

### Command Line (Legacy)

**Batch Process PDF:**
```bash
python dataprocessor.py
```
Processes PDF specified in `dataprocessor.py` and stores in ChromaDB.

**Query via CLI:**
```bash
python QueryProcessor.py
```
Asks the predefined question from the HR policy.

---

## 🔑 How Isolation Works

### UUID-Based Namespacing

Each PDF upload creates a **unique namespace**:

```python
namespace = str(uuid.uuid4())  # e.g., "a1b2c3d4-e5f6-47g8-h9i0-j1k2l3m4n5o6"
```

### Storage Flow

1. **Upload PDF #1** → UUID `uuid-001` → Chunks stored in collection `uuid-001`
2. **Upload PDF #2** → UUID `uuid-002` → Chunks stored in collection `uuid-002`
3. **Query PDF #1** → Searches only collection `uuid-001`
4. **Query PDF #2** → Searches only collection `uuid-002`

### Result

✅ **No Chunk Mixing**: Each PDF has isolated data  
✅ **Multi-Session Support**: Multiple users can upload different PDFs  
✅ **Persistent Storage**: All PDFs retained in ChromaDB  

---

## 🔄 Data Flow

```
Upload PDF
    ↓
[PDF Reader] → Extracts text from PDF
    ↓
[Chunker] → Splits into 900-char chunks (150 overlap)
    ↓
[Cohere Embeddings] → Converts chunks to vectors
    ↓
[ChromaDB] → Stores vectors in collection[uuid]
    ↓
User Asks Question
    ↓
[Cohere Embeddings] → Converts query to vector
    ↓
[ChromaDB] → Similarity search in collection[uuid]
    ↓
[Relevant Chunks] → Top 4 matching chunks
    ↓
[Cohere LLM] → Generates answer with context
    ↓
Display Response
```

---

## 🚨 Error Handling

| Error | Handling |
|-------|----------|
| No PDF uploaded | Info message: "Please upload a PDF file" |
| PDF processing fails | Error display with exception message |
| No relevant chunks found | Warning: "No relevant information found in the PDF" |
| API key missing | Initialization error with clear message |
| LLM generation fails | Error message with exception details |

---

## 📊 Configuration

### Chunk Settings (in `chunker.py`)
```python
chunk_size = 900        # Characters per chunk
chunk_overlap = 150     # Overlap between chunks
```

### Query Settings (in `vectorstore.py`)
```python
top_k = 4              # Number of chunks to retrieve
```

### Cohere Model
```python
model = "embed-english-v3.0"  # Embedding model
```

---

## 💰 Cost

| Service | Tier | Cost |
|---------|------|------|
| **Cohere Embeddings** | Free | Up to 100,000 tokens/month |
| **Cohere LLM** | Free | Included in free tier |
| **ChromaDB** | Local | Free |
| **Streamlit** | Free (Cloud optional) | Free for local |
| **Total Cost** | | **$0 (Forever Free!)** |

---

## 🔐 Security & Privacy

✅ **Local Processing**: All PDFs processed on your machine  
✅ **No Data Persistence**: Temp files auto-deleted  
✅ **API Key Security**: Stored in `.env` (never committed)  
✅ **Isolated Collections**: User data separated by UUID  

---

## 📈 Scaling Potential

**Current Capabilities:**
- ✅ Single or multiple PDFs per session
- ✅ Hundreds of chunks per PDF
- ✅ Real-time processing

**Future Enhancements:**
- 🔜 Chat history & conversation memory
- 🔜 Multi-PDF cross-document search
- 🔜 Web deployment (Streamlit Cloud, Vercel)
- 🔜 User authentication & multi-tenant support
- 🔜 PDF upload from URLs
- 🔜 Export answers as PDF/Word docs

---

## 🐛 Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### Streamlit not running
```bash
.\.venv\Scripts\python -m streamlit run app.py
```

### No answers from Cohere
1. Check `.env` has `COHERE_API_KEY`
2. Verify API key is valid: https://api.cohere.ai/
3. Check Cohere free tier usage limits
4. Try a simpler question

### Chunks not being found
- Upload a new PDF (different namespace)
- Check PDF is text-extractable (not scanned image)
- Try broader question keywords

---

## 📄 Sample Questions

### For HR Policy PDFs:
- "What is the annual leave policy?"
- "What are the working hours?"
- "How much notice is required for resignation?"
- "What benefits do employees get?"

### For General PDFs:
- "Summarize the main points"
- "What is [topic] explained in?"
- "List the key findings"
- "How does [process] work?"

---

## 📝 Files Overview

| File | Purpose |
|------|---------|
| `app.py` | **Main Streamlit app** - User interface & orchestration |
| `vectorstore.py` | ChromaDB operations (store, search, namespace management) |
| `llm.py` | Cohere LLM query interface |
| `pdfreader.py` | PyPDF text extraction |
| `chunker.py` | Text splitting with overlap logic |
| `dataprocessor.py` | Batch processing script for PDFs |
| `QueryProcessor.py` | CLI query interface |
| `requirements.txt` | Python package dependencies |

---

## 🎓 Learning Resources

**RAG Concepts:**
- [LangChain RAG Docs](https://docs.langchain.com/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Cohere API Docs](https://docs.cohere.com/)

**Streamlit:**
- [Streamlit Docs](https://docs.streamlit.io/)
- [Streamlit Components](https://streamlit.io/components)

**Vector Databases:**
- [What is RAG?](https://docs.cohere.com/docs/retrieval-augmented-generation)
- [Vector Search Basics](https://www.elastic.co/what-is/vector-search)

---

## 🤝 Contributing

Found a bug? Want to improve something?
1. Document the issue clearly
2. Test your proposed fix
3. Submit with detailed explanation

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author Notes

**Build Date:** March 16, 2026  
**Version:** 1.0.0  
**Status:** ✅ Production Ready  

This RAG system demonstrates:
- ✅ Dynamic vector database management
- ✅ Session-based user isolation
- ✅ Error handling & user feedback
- ✅ Clean architecture with separation of concerns
- ✅ Zero-cost AI solution using free APIs

**Key Innovation:** UUID-based namespace isolation for unlimited PDF uploads without data mixing.

---

## 📞 Support

For questions or issues:
1. Check the Troubleshooting section
2. Review API documentation (Cohere, ChromaDB, LangChain)
3. Check your `.env` file configuration
4. Verify internet connection for API calls

---

## 🎉 Success!

Your RAG PDF Assistant is ready to:
- 📤 Accept any PDF upload
- ⚙️ Process with zero config
- 🤖 Answer questions instantly
- 💾 Store data dynamically
- 🔐 Keep everything private

**Start by running:** `streamlit run app.py`

Enjoy! 🚀
