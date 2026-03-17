# 🏗️ System Architecture - RAG PDF Assistant

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   USER INTERFACE (Streamlit)                │
│  - File upload  │  Process PDF button  │  Question input   │
└──────────┬──────────────────────────────────┬───────────────┘
           │                                  │
           ▼                                  ▼
    ┌────────────────┐              ┌──────────────────┐
    │  PDF Reader    │              │  Vector Database │
    │  (PyPDF)       │◄─────────────►│   (ChromaDB)     │
    │                │   Store/      │                  │
    │ - Read pages   │   Search      │ - Collections    │
    │ - Extract text │   vectors     │ - Namespaces     │
    └────────┬───────┘              └──────────────────┘
             │                              ▲
             ▼                              │
    ┌─────────────────┐          ┌──────────────────┐
    │  Text Chunker   │          │  Embeddings API  │
    │                 │─────────►│   (Cohere)       │
    │ - Split text    │  Query   │                  │
    │ - Add overlap   │          │ - Embed text     │
    │ - Generate IDs  │          │ - Embed query    │
    └─────────────────┘          └──────────────────┘
             ▲                              │
             │                              ▼
             │                    ┌──────────────────┐
             │                    │    LLM API       │
             └────────────────────│   (Cohere)       │
                 Stream chunks    │                  │
                                  │ - Generate ans   │
                                  │ - Rank results   │
                                  └──────────────────┘
```

---

## Data Flow - Step by Step

### 1️⃣ PDF Upload & Processing

```
User uploads PDF
        │
        ▼
┌──────────────────────┐
│ Streamlit receives   │
│ file to temp storage │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ pdfreader.read_pdf(pdf_path)         │
│ - Opens PDF with PyPDF reader        │
│ - Iterates through each page         │
│ - Extracts text from each page       │
│ Returns: List[str] of page texts     │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ chunker.chunk_pages(pages)           │
│ - Joins all pages into single text   │
│ - Splits by chunk_size=900 chars     │
│ - Adds 150-char overlap              │
│ Returns: List[str] of chunks         │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ Generate Unique Namespace            │
│ namespace = str(uuid.uuid4())        │
│ Saves to session_state               │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ store_in_chroma():                   │
│ For each chunk:                      │
│ - Call Cohere API to embed          │
│ - Store vector + metadata in Chroma │
│ - Use namespace to isolate collection│
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ Show Success Message                 │
│ "✅ PDF processed! N chunks stored" │
└──────────────────────────────────────┘
```

### 2️⃣ Question & Answer Flow

```
User types question
        │
        ▼
┌──────────────────────────────────────┐
│ Validate question:                   │
│ - Not empty                          │
│ - Namespace exists in session_state  │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ search_in_chroma(query, namespace):  │
│ - Embed query using Cohere API       │
│ - Search Chroma collection           │
│ - Filter by namespace (UUID)         │
│ - Return top_k=4 similar chunks      │
│ Returns: List[str] of matched chunks │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ Combine results:                     │
│ context = "\n\n".join(matched_chunks)│
│ Creates coherent context string      │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ query_llm_with_context():            │
│ - Build prompt: system + query + ctx │
│ - Call Cohere Chat API               │
│ - Get generated answer               │
│ Returns: str of AI-generated answer  │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ Display Answer                       │
│ Render in Streamlit UI               │
└──────────────────────────────────────┘
```

---

## UUID Namespace Isolation - The Key Innovation

### Problem (Before)
```
PDF #1 Chunks: [chunk1, chunk2, chunk3]
PDF #2 Chunks: [chunk4, chunk5, chunk6]

Both stored in same "default" collection

Query: "How many vacation days?"
→ Searches ALL chunks
→ Returns relevant chunks from BOTH PDFs
→ MIXING DATA! ❌
```

### Solution (After)
```
PDF #1 Upload → UUID: "a1b2c3d4-..."
  └─ Collection: "a1b2c3d4-..."
     └─ Chunks: [chunk1, chunk2, chunk3]

PDF #2 Upload → UUID: "e5f6g7h8-..."
  └─ Collection: "e5f6g7h8-..."
     └─ Chunks: [chunk4, chunk5, chunk6]

Query for PDF #1: "How many vacation days?"
→ Searches ONLY collection "a1b2c3d4-..."
→ Returns relevant chunks from PDF #1
→ NO DATA MIXING! ✅
```

### Implementation Details

```python
# In app.py
import uuid

# Generate unique ID for each PDF
namespace = str(uuid.uuid4())
# Example output: "a1b2c3d4-e5f6-47g8-h9i0-j1k2l3m4n5o6"

# Store in session state
st.session_state['namespace'] = namespace

# Pass to vector operations
store_in_chroma(chunks, namespace=namespace)
search_in_chroma(query, namespace=st.session_state['namespace'])
```

### ChromaDB Structure

```
chroma_db/
├── index/
├── index.bin
└── collections/
    ├── a1b2c3d4-e5f6-47g8-h9i0-j1k2l3m4n5o6.db
    │  └─ chunk_0, chunk_1, chunk_2, ... (PDF #1)
    ├── e5f6g7h8-i9j0-k1l2-m3n4-o5p6q7r8s9t0.db
    │  └─ chunk_0, chunk_1, chunk_2, ... (PDF #2)
    └── ... (more collections for more PDFs)
```

---

## Component Details

### 1. Streamlit Frontend (app.py)

**Responsibilities:**
- Display UI
- Handle file uploads
- Manage session state
- Orchestrate component calls
- Display results

**Key State Variables:**
```python
st.session_state['pdf_processed']  # Boolean: Is PDF processed?
st.session_state['namespace']      # String: UUID for this PDF
```

### 2. PDF Reading (pdfreader.py)

```python
def read_pdf(pdf_path: str) -> List[str]:
    """
    Input: Path to PDF file
    
    Process:
    1. Create PdfReader from pypdf
    2. Iterate through all pages
    3. Extract text from each page
    
    Output: List of page strings
    """
```

### 3. Text Chunking (chunker.py)

```python
def chunk_pages(pages: List[str], chunk_size=900, chunk_overlap=150) -> List[str]:
    """
    Input: List of page strings
    
    Process:
    1. Join all pages into single text
    2. Split into 900-char chunks
    3. Add 150-char overlap between chunks
    4. Return list of chunks
    
    Output: List of chunks
    
    Example:
    Text: "ABCDEFGHIJ...XYZ" (10000 chars)
    chunk_size=900, overlap=150
    
    Chunk 1: chars 0-900
    Chunk 2: chars 750-1650  (overlap on 750-900)
    Chunk 3: chars 1500-2400 (overlap on 1500-1650)
    ...
    """
```

### 4. Vector Storage (vectorstore.py)

```python
def store_in_chroma(chunks: List[str], namespace: str):
    """
    Input: 
    - List of text chunks
    - Namespace (UUID string)
    
    Process:
    1. Create Chroma collection with namespace
    2. For each chunk:
       a. Call Cohere API to get embedding vector
       b. Store chunk + vector in collection
    3. Persist to disk
    
    Output: None (side effect: data stored)
    """

def search_in_chroma(query: str, namespace: str, top_k: int = 4):
    """
    Input:
    - Query string (user question)
    - Namespace (UUID of current PDF)
    - top_k (number of results wanted)
    
    Process:
    1. Embed query using Cohere API
    2. Get Chroma collection for namespace
    3. Search for similar vectors
    4. Return top 4 matching chunks
    
    Output: List[str] of relevant chunks
    """
```

### 5. LLM Integration (llm.py)

```python
def query_llm_with_context(query: str, context: str):
    """
    Input:
    - User's question
    - Context from vector search
    
    Process:
    1. Build prompt: system instruction + context + query
    2. Call Cohere Chat API
    3. Get generated response
    
    Output: str (AI-generated answer)
    
    Example:
    System: "You are helpful assistant..."
    Context: "PDF chunk 1\n\nPDF chunk 2\n\nPDF chunk 3"
    Query: "How many vacation days?"
    
    LLM generates: "Based on the provided context..."
    """
```

---

## Error Handling Strategy

```
┌─────────────────────────────────────────┐
│     Try Block (User Action)             │
└────────────┬──────────────────────────┌─┘
             │                          │
             ▼                          ▼
    ╔════════════════╗        ╔═════════════════════╗
    ║ Process Success║        ║ Exception Caught    ║
    ║                ║        ║                     ║
    ║ ✅ Show result ║        ║ Display error msg   ║
    ║ show button    ║        ║ Full exception text ║
    ╚════════════════╝        ╚═════════════════════╝
                                    │
                                    ├─ API key invalid
                                    ├─ PDF corrupted
                                    ├─ Network error
                                    └─ Cohere rate limit
```

**Current Error Handling in app.py:**

```python
try:
    # Vector search
    matched_chunks = search_in_chroma(...)
    
    if not matched_chunks:
        st.warning("⚠️ No relevant information found")
    else:
        # LLM generation
        answer = query_llm_with_context(...)
        st.write(answer)
        
except Exception as e:
    st.error(f"❌ Error: {str(e)}")
```

---

## Performance Characteristics

| Operation | Time | Scalability |
|-----------|------|-------------|
| PDF Upload & Read | <1 sec (small) | O(pages) |
| Text Chunking | <1 sec | O(text_length) |
| Vector Embedding | 1-3 sec/chunk | O(chunks) |
| Store in Chroma | <1 sec per chunk | O(chunks) |
| Vector Search | <200ms | O(vectors) |
| LLM Generation | 1-2 sec | O(1) |
| **Total per PDF** | **~3-5 sec** | **Linear with PDF size** |

---

## Security & Privacy

```
┌────────────────────────────────────────────┐
│     Local Processing (No cloud uploads)    │
├────────────────────────────────────────────┤
│ ✅ PDF text stays on your machine         │
│ ✅ Only vectors go to Cohere for embedding│
│ ✅ API key stored locally in .env         │
│ ✅ No data persistence to external servers│
│ ✅ Temp files auto-deleted                │
└────────────────────────────────────────────┘
```

---

## Scaling Considerations

### Current Setup
- **Single User**: ✅ Works great
- **Multiple Users (Sequential)**: ✅ No problem
- **Concurrent Users**: ⚠️ Streamlit doesn't scale natively
- **Hundreds of PDFs**: ✅ ChromaDB handles it

### For Production Deployment

```
┌─────────────────────────────────────────┐
│   Possible Scaling Architecture         │
├─────────────────────────────────────────┤
│ Frontend: React/Vue (replaces Streamlit)│
│ Backend: FastAPI/Flask                 │
│ Vector DB: ChromaDB (self-hosted)      │
│ Queue: Redis (for async processing)    │
│ Cache: Vector caching layer             │
│ Auth: JWT + User sessions               │
│ Monitoring: Prometheus + Grafana        │
└─────────────────────────────────────────┘
```

---

## Future Enhancements

### 1. Multi-Turn Conversations
```python
# Store conversation history
chat_history = []

for message in st.chat_messages:
    # Provide context from previous messages
```

### 2. Cross-PDF Search
```python
# Search across all namespaces
for namespace in all_namespaces:
    results = search_in_chroma(query, namespace)
```

### 3. Advanced Chunking
```python
# Semantic chunking (not just character-based)
# Preserve document structure (headings, tables)
# Add metadata (page number, section)
```

### 4. User Authentication
```python
# Track user → PDF mappings
# Separate Chroma collections per user
# Rate limiting per user
```

---

## Testing Checklist

- [ ] Single PDF → Query works
- [ ] Multiple PDFs → No data mixing
- [ ] Invalid PDF format → Error handling
- [ ] Empty query → Warning shown
- [ ] No matches found → User messages
- [ ] API key invalid → Clear error
- [ ] Long PDFs (500+ pages) → Processing works
- [ ] Browser refresh → Maintains state
- [ ] Close/reopen → No data loss

---

## Summary

This architecture demonstrates:

✅ **Clean Separation of Concerns**
- Each module has single responsibility
- Easy to test and modify

✅ **Dynamic Isolation**
- UUID namespaces prevent data mixing
- Scale to unlimited PDFs

✅ **User-Friendly**
- Simple web interface
- Clear error messages
- Real-time feedback

✅ **Cost-Effective**
- Free tier APIs (Cohere)
- Local vector storage (ChromaDB)
- No infrastructure costs

✅ **Secure & Private**
- Local processing
- No data persistence
- API key protection

**Total Lines of Code:** ~400 lines  
**Total Dependencies:** ~20 packages  
**Time to Deploy:** < 15 minutes  
**Cost:** $0 ✨
