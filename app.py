import streamlit as st
from pdfreader import read_pdf
from chunker import chunk_pages
from vectorstore import store_in_chroma, search_in_chroma
from llm import query_llm_with_context
import tempfile
import os
import uuid

# Set page configuration
st.set_page_config(
    page_title="AI PDF Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional look
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        background-color: #1f77b4;
        color: white;
        border-radius: 5px;
        border: none;
        padding: 10px 20px;
        font-size: 16px;
    }
    .stButton>button:hover {
        background-color: #0056b3;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 10px;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .warning-message {
        background-color: #fff3cd;
        color: #856404;
        padding: 10px;
        border-radius: 5px;
        border: 1px solid #ffeaa7;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 10px;
        border-radius: 5px;
        border: 1px solid #f5c6cb;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'pdf_processed' not in st.session_state:
    st.session_state['pdf_processed'] = False
if 'namespace' not in st.session_state:
    st.session_state['namespace'] = None

# Sidebar
with st.sidebar:
    st.header("📋 Instructions")
    st.markdown("""
    1. **Upload PDF**: Select a PDF document from your device.
    2. **Process Document**: Click 'Process PDF' to analyze and index the content.
    3. **Ask Questions**: Enter your questions about the document's content.
    4. **Get Answers**: Receive AI-powered responses based on the document.
    """)
    st.markdown("---")
    st.markdown("**Tech Stack:** Streamlit, Cohere AI, ChromaDB")

# Main content
st.markdown('<div class="main-header">🤖 AI-Powered PDF Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Intelligent Document Question-Answering System</div>', unsafe_allow_html=True)

# Layout with columns
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📤 Upload & Process Document")
    uploaded_file = st.file_uploader("Select a PDF file", type="pdf", help="Upload a PDF document to analyze")
    pdf_path = None

    if uploaded_file is not None:
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            pdf_path = tmp_file.name

        st.info(f"📄 File uploaded: {uploaded_file.name}")

        # Process button
        if st.button("🔄 Process PDF", help="Analyze and index the PDF content"):
            with st.spinner("🔍 Processing document..."):
                try:
                    # Read PDF
                    pages = read_pdf(pdf_path)

                    # Chunk text
                    chunks = chunk_pages(pages, chunk_size=900, chunk_overlap=150)

                    # Generate unique namespace for this PDF
                    namespace = str(uuid.uuid4())
                    st.session_state['namespace'] = namespace

                    # Store chunks in vector store
                    store_in_chroma(chunks, namespace=namespace)

                    st.success(f"✅ Document processed successfully! {len(chunks)} text chunks indexed.")
                    st.session_state['pdf_processed'] = True
                except Exception as e:
                    st.error(f"❌ Error processing PDF: {str(e)}")

        # Clean up temp file
        if pdf_path and os.path.exists(pdf_path):
            os.unlink(pdf_path)

    else:
        st.info("👆 Please upload a PDF file to begin.")

with col2:
    if st.session_state.get('pdf_processed', False) and st.session_state.get('namespace'):
        st.subheader("❓ Ask Questions")
        query = st.text_input("Enter your question about the document:", placeholder="e.g., What are the main findings?")

        if st.button("🚀 Get Answer", help="Generate AI response based on document content"):
            if query.strip():
                with st.spinner("🤔 Analyzing and generating response..."):
                    try:
                        # Search vector store
                        matched_chunks = search_in_chroma(query, namespace=st.session_state['namespace'])

                        if not matched_chunks:
                            st.warning("⚠️ No relevant information found. Try rephrasing your question.")
                        else:
                            # Generate answer
                            context = "\n\n".join(matched_chunks)
                            answer = query_llm_with_context(query, context)

                            st.subheader("💡 Answer:")
                            st.write(answer)
                            st.markdown("---")
                            st.caption("Response generated using AI analysis of the uploaded document.")
                    except Exception as e:
                        st.error(f"❌ Error generating answer: {str(e)}")
            else:
                st.warning("⚠️ Please enter a question.")
    else:
        st.info("📋 Process a PDF first to start asking questions.")

# Footer
st.markdown("---")
st.markdown("**Built with ❤️ using Streamlit, Cohere AI, and ChromaDB** | Demo for AI-powered document analysis")