from typing import List, Tuple
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.docstore.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

# Initialize OpenAI embeddings once — used for both indexing and searching
embeddings = OpenAIEmbeddings()

# Step 1: Split the raw text into overlapping chunks
def split_text(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> List[Document]:
    """
    Split the text into smaller overlapping chunks using LangChain's RecursiveCharacterTextSplitter.
    
    Args:
        text (str): The full document text.
        chunk_size (int): Size of each chunk (in characters).
        chunk_overlap (int): Overlap between consecutive chunks (in characters).

    Returns:
        List[Document]: A list of LangChain Document objects with chunked text.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,               # max size of each chunk
        chunk_overlap=chunk_overlap,         # overlap to preserve context
        separators=["\n\n", "\n", ".", " "]  # where to try to split (in order)
    )
    chunks = splitter.create_documents([text])  # returns a list of Document objects
    return chunks


# Step 2: Create and save a FAISS index from document chunks
def create_faiss_index(
    chunks: List[Document],
    index_path: str
) -> FAISS:
    """
    Generate OpenAI embeddings for each chunk and create a FAISS index.

    Args:
        chunks (List[Document]): Text chunks to embed and store.
        index_path (str): Directory path to save the FAISS index.

    Returns:
        FAISS: The created FAISS vector store object.
    """
    vectorstore = FAISS.from_documents(chunks, embeddings)  
    vectorstore.save_local(index_path)                      
    return vectorstore


# Step 3: Load an existing FAISS index from disk
def load_faiss_index(index_path: str, embeddings):
    return FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)


# Step 4: Search for similar chunks given a user query
def search_similar_chunks(
    query: str,
    vectorstore: FAISS,
    k: int = 5
) -> List[Tuple[Document, float]]:
    """
    Perform a semantic search in the FAISS vector store to find top-k similar chunks.

    Args:
        query (str): The user question or prompt.
        vectorstore (FAISS): The FAISS index to search in.
        k (int): Number of top similar chunks to retrieve.

    Returns:
        List[Tuple[Document, float]]: List of (Document chunk, similarity score).
    """
    results = vectorstore.similarity_search_with_score(query, k=k)  # returns tuples (Document, score)
    return results
