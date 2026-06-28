import streamlit as st

from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="PDF Chatbot",
    page_icon="📚"
)

st.title("📚 PDF RAG Chatbot")
st.write("Ask questions from your PDF")

# ------------------ Embeddings ------------------
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# ------------------ Qdrant Connection ------------------
@st.cache_resource
def get_vector_store():
    client = QdrantClient(
        host="localhost",
        port=6333,
        timeout=60
    )

    return QdrantVectorStore(
        client=client,
        collection_name="pdf_collection",
        embedding=embeddings,
    )

vector_store = get_vector_store()

# ------------------ LLM ------------------
llm = ChatOllama(
    model="llama3",
    temperature=0
)

# If llama3 is slow on your PC, use this instead:
# llm = ChatOllama(
#     model="qwen2.5-coder:3b",
#     temperature=0
# )

# ------------------ User Input ------------------
question = st.text_input("Enter your question")

# ------------------ Ask Button ------------------
if st.button("Ask"):

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Searching PDF..."):

                docs = vector_store.similarity_search(
                    question,
                    k=4
                )

                context = "\n\n".join(
                    doc.page_content
                    for doc in docs
                )

            st.success(f"Retrieved {len(docs)} chunks.")

            with st.spinner("Generating Answer..."):

                prompt = f"""
You are a helpful AI assistant.

Answer ONLY from the provided context.

Context:
{context}

Question:
{question}

Answer:
"""

                response = llm.invoke(prompt)

                st.subheader("Answer")
                st.write(response.content)

            with st.expander("Retrieved Context"):
                for i, doc in enumerate(docs):
                    st.write(f"### Chunk {i+1}")
                    st.write(doc.page_content)

        except Exception as e:
            st.error(f"Error: {e}")