
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


CHROMA_DIR = "vector_db"
COLLECTION_NAME = "email_conversations"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"}
    )


def build_vector_store(email_text: str, conversation_id: str = "default") -> Chroma:

    print("Building Email Vector Store")

    # Step 1: Split email conversation into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_text(email_text)

    # Step 2: Convert chunks into Documents
    docs = [
        Document(
            page_content=chunk,
            metadata={
                "chunk_index": i,
                "conversation_id": conversation_id
            }
        )
        for i, chunk in enumerate(chunks)
    ]

    # Step 3: Generate embeddings
    embeddings = get_embeddings()

    # Step 4: Store documents in ChromaDB
    vector_store = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DIR,
        ids=[
            f"{conversation_id}_{i}"
            for i in range(len(docs))
        ]
    )

    print("Email Vector Store Created Successfully")

    return vector_store


def load_vector_store() -> Chroma:

    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR
    )

    return vector_store


def get_retriever(
    vector_store: Chroma,
    k: int = 4,
    conversation_id: str = "default"
):

    # Step 1: Create Semantic Search Retriever
    vector_retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": k,
            "filter": {
                "conversation_id": conversation_id
            }
        }
    )

    # Step 2: Get documents for BM25 Search
    stored_data = vector_store.get(
        where={"conversation_id": conversation_id},
        include=["documents", "metadatas"]
    )

    # Step 3: Convert stored documents into LangChain Documents
    docs = [
        Document(
            page_content=content,
            metadata=metadata
        )
        for content, metadata in zip(
            stored_data["documents"],
            stored_data["metadatas"]
        )
    ]

    if not docs:
        raise ValueError(
            f"No documents found for conversation_id: {conversation_id}"
        )

    # Step 4: Create BM25 Retriever
    bm25_retriever = BM25Retriever.from_documents(docs)
    bm25_retriever.k = k

    # Step 5: Combine Semantic Search + BM25 Search
    hybrid_retriever = EnsembleRetriever(
        retrievers=[
            vector_retriever,
            bm25_retriever
        ],
        weights=[0.5, 0.5]
    )

    return hybrid_retriever
