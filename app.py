import numpy as np
import faiss
import streamlit as st
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from transformers import pipeline

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="PDF Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 PDF Chatbot")
st.caption("Chat with your document like ChatGPT")

# ------------------ SESSION STATE ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "index" not in st.session_state:
    st.session_state.index = None
    st.session_state.chunks = None
    st.session_state.embed_model = None
    st.session_state.llm = None

# ------------------ LOAD MODELS ------------------
@st.cache_resource
def load_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

@st.cache_resource
def load_llm():
    return pipeline(
        "text2text-generation",
        model="google/flan-t5-base",
        max_length=256
    )

# ------------------ SIDEBAR ------------------
with st.sidebar:
    st.header("📄 Upload PDF")
    uploaded_file = st.file_uploader("Choose a PDF", type="pdf")

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.experimental_rerun()

# ------------------ PROCESS DOCUMENT ------------------
if uploaded_file and st.session_state.index is None:
    with st.spinner("Processing document..."):
        reader = PdfReader(uploaded_file)
        text = ""

        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=300,
            chunk_overlap=80
        )

        chunks = splitter.split_text(text)

        embed_model = load_embedding_model()
        embeddings = embed_model.encode(chunks)
        embeddings = np.array(embeddings).astype("float32")

        index = faiss.IndexFlatL2(embeddings.shape[1])
        index.add(embeddings)

        st.session_state.index = index
        st.session_state.chunks = chunks
        st.session_state.embed_model = embed_model
        st.session_state.llm = load_llm()

    st.success("✅ Document ready. Start chatting!")

# ------------------ DISPLAY CHAT ------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ------------------ CHAT INPUT ------------------
query = st.chat_input("Ask something about the document...")

if query and st.session_state.index:
    # User message
    st.session_state.messages.append(
        {"role": "user", "content": query}
    )

    with st.chat_message("user"):
        st.markdown(query)

    # Retrieval
    query_embedding = st.session_state.embed_model.encode([query]).astype("float32")
    _, indices = st.session_state.index.search(query_embedding, k=5)

    context = "\n\n".join(
        [st.session_state.chunks[i] for i in indices[0]]
    )

    # Prompt
    prompt = f"""
You are a helpful assistant answering questions from a document.

Context:
{context}

Question:
{query}

Answer clearly and concisely:
"""

    answer = st.session_state.llm(prompt)[0]["generated_text"]

    # Assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)
