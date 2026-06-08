import streamlit as st
import sys
import importlib
import shutil
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BACKEND_PATH = PROJECT_ROOT / "backend"
CHROMA_DB_PATH = PROJECT_ROOT / "local_chroma_db"

sys.path.insert(0, str(BACKEND_PATH))


document_loader = importlib.import_module("core.document_loader")
text_chunker = importlib.import_module("core.text_chunker")
vector_store_module = importlib.import_module("core.vector_store")
rag_engine = importlib.import_module("core.rag_engine")

load_document = document_loader.load_document
chunk_text = text_chunker.chunk_text
LocalVectorStore = vector_store_module.LocalVectorStore
build_grounded_answer = rag_engine.build_grounded_answer


st.set_page_config(
    page_title="Cloud-Native AI Support Assistant",
    page_icon="☁️",
    layout="wide"
)

st.title("Cloud-Native AI Support Assistant")
st.caption("Local MVP today. AWS serverless architecture next.")

with st.sidebar:
    st.header("Project Controls")

    if st.button("Reset Local Index"):
        if CHROMA_DB_PATH.exists():
            shutil.rmtree(CHROMA_DB_PATH)
            st.success(
                "Local vector index deleted. Restart the app before indexing again.")
        else:
            st.info("No local index found.")

    st.markdown("---")
    st.markdown("**Current version:** Local RAG MVP")
    st.markdown("**Next version:** AWS S3 + Lambda")

vector_store = LocalVectorStore(
    persist_directory=str(CHROMA_DB_PATH)
)

uploaded_file = st.file_uploader(
    "Upload a support document",
    type=["txt", "pdf"]
)

if uploaded_file:
    upload_dir = PROJECT_ROOT / "uploaded_documents"
    upload_dir.mkdir(exist_ok=True)

    file_path = upload_dir / uploaded_file.name

    with open(file_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Index Document"):
        with st.spinner("Reading, chunking, and indexing document..."):
            text = load_document(str(file_path))
            chunks = chunk_text(text)
            vector_store.add_chunks(chunks, uploaded_file.name)

        st.success(f"Indexed {len(chunks)} chunks from {uploaded_file.name}")

st.divider()

question = st.text_input("Ask a question about the uploaded documents")

if st.button("Ask") and question:
    with st.spinner("Retrieving relevant document sections..."):
        matches = vector_store.search(question, top_k=2)
        result = build_grounded_answer(question, matches)

    st.subheader("Answer")
    st.write(result["answer"])

    st.subheader("Sources")
    for source in result["sources"]:
        with st.expander(
            f"{source['document_name']} — Chunk {source['chunk_id']}"
        ):
            st.write(source["text"])
