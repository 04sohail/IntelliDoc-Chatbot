import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from loaders.document_loader import load_document
from rag.vector_store import split_text, create_faiss_index, load_faiss_index
from rag.rag_chain import load_rag_chain, get_answer
from langchain_openai import OpenAIEmbeddings

load_dotenv()

UPLOAD_DIR = Path("data/uploaded_docs")
INDEX_DIR = Path("faiss_index")

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
INDEX_DIR.mkdir(parents=True, exist_ok=True)

embeddings = OpenAIEmbeddings()

st.set_page_config(page_title="IntelliDoc", page_icon="🧠", layout="centered")

# Updated CSS for a nicer, centered container with shadows and subtle colors
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap');

    body {
        font-family: 'Inter', sans-serif;
        background-color: #f0f2f6;
        margin: 0;
        padding: 0;
    }

    /* Main container: centered with max-width */
    .main {
        max-width: 720px;
        margin: 3rem auto 4rem auto;
        padding: 2.5rem 3rem;
        border-radius: 15px;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
        color: #222;
    }

    h1 {
        text-align: center;
        color: #2c3e50;
        font-weight: 600;
        font-size: 2.8rem;
        margin-bottom: 0.5rem;
    }

    .subtitle {
        text-align: center;
        color: #7f8c8d;
        font-weight: 500;
        margin-bottom: 2rem;
        font-size: 1.1rem;
        letter-spacing: 0.02em;
    }

    /* Upload section styling */
    .upload-section {
        background-color: #ecf0f1;
        border: 2px dashed #bdc3c7;
        padding: 2rem;
        border-radius: 12px;
        text-align: center;
        font-size: 1.1rem;
        color: #34495e;
        transition: border-color 0.3s ease, background-color 0.3s ease;
        margin-bottom: 2.5rem;
    }
    .upload-section:hover {
        border-color: #2980b9;
        background-color: #d6eaf8;
        cursor: pointer;
    }

    /* Messages */
    .message-box {
        padding: 1rem 1.2rem;
        border-radius: 16px;
        margin-bottom: 1rem;
        font-size: 1rem;
        line-height: 1.45;
        max-width: 80%;
        box-shadow: 0 2px 8px rgb(0 0 0 / 0.1);
        word-break: break-word;
    }

    .user .message-box {
        background-color: #3498db;
        margin-left: auto;
        border-bottom-right-radius: 2px;
    }

    .assistant .message-box {
        background-color: #ecf0f1;
        color: #2c3e50;
        margin-right: auto;
        border-bottom-left-radius: 2px;
    }

    /* Chat input style override */
    .stTextInput>div>div>input {
        border-radius: 10px;
        border: 1.8px solid #2980b9 !important;
        padding: 0.65rem 1rem !important;
        font-size: 1.05rem !important;
    }

    /* Submit button styling */
    .stButton>button {
        background-color: #2980b9;
        font-weight: 600;
        padding: 0.55rem 1.5rem;
        border-radius: 12px;
        border: none;
        transition: background-color 0.3s ease;
        margin-top: 0.5rem;
        width: 100%;
        max-width: 150px;
        display: block;
        margin-left: auto;
        margin-right: auto;
        cursor: pointer;
    }

    .stButton>button:hover {
        background-color: #1c5980;
    }

    /* Success and info messages */
    .stSuccess, .stInfo {
        border-left: 5px solid #2980b9 !important;
        padding-left: 1rem !important;
        font-weight: 600 !important;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #95a5a6;
        font-size: 0.9rem;
        margin-top: 4rem;
        font-style: italic;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main">', unsafe_allow_html=True)

st.markdown('<h1>🧠 IntelliDoc</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Ask your documents anything — powered by RAG & AI</p>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "qa_chain" not in st.session_state:
    st.session_state.qa_chain = None

uploaded_file = st.file_uploader(
    "📤 Upload a document (PDF, DOCX, TXT, JSON)",
    type=["pdf", "docx", "txt", "json"],
    label_visibility="collapsed",
)
st.markdown('</div>', unsafe_allow_html=True)

if uploaded_file:
    file_path = UPLOAD_DIR / uploaded_file.name
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    raw_text = load_document(file_path)
    chunks = split_text(raw_text)


    with st.spinner("⚙️ Processing and indexing your document..."):
        index_path = INDEX_DIR / Path(uploaded_file.name).stem

        if (index_path / "index.faiss").exists():
            vectorstore = load_faiss_index(str(index_path), embeddings)
        else:
            vectorstore = create_faiss_index(chunks, str(index_path))

    st.session_state.qa_chain = load_rag_chain(str(index_path))
    st.success("🧠 RAG system is ready! You can now ask questions.", icon="🧠")

if st.session_state.qa_chain:
    st.markdown("### 💬 Chat with Your Document")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(
                f'<div class="message-box {msg["role"]}">{msg["content"]}</div>',
                unsafe_allow_html=True,
            )

    user_input = st.chat_input("Ask a question about your document...")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.chat_message("user"):
            st.markdown(
                f'<div class="message-box user">{user_input}</div>',
                unsafe_allow_html=True,
            )

        with st.chat_message("assistant"):
            with st.spinner("🧠 Generating answer..."):
                answer = get_answer(st.session_state.qa_chain, user_input)
                st.markdown(
                    f'<div class="message-box assistant">{answer}</div>',
                    unsafe_allow_html=True,
                )
        st.session_state.messages.append({"role": "assistant", "content": answer})

st.markdown("""
    <div class="footer">
        Made SK Using LangChain, LangSmith & Streamlit.
    </div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
