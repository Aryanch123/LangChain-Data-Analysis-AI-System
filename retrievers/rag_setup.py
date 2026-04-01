"""RAG (Retrieval-Augmented Generation) setup with Chroma vector database."""

import os
from pathlib import Path
from typing import List, Optional
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain.schema import Document
from config import VECTOR_DB_PATH, CHUNK_SIZE, CHUNK_OVERLAP, RETRIEVAL_K, OPENAI_API_KEY


def initialize_embeddings():
    """Initialize OpenAI embeddings."""
    return OpenAIEmbeddings(
        openai_api_key=OPENAI_API_KEY,
        model="text-embedding-3-small"
    )


def create_text_splitter():
    """Create a text splitter for chunking documents."""
    return RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""]
    )


def load_documents_from_directory(directory_path: str) -> List[Document]:
    """Load all text documents from a directory."""
    if not os.path.exists(directory_path):
        return []
    
    loader = DirectoryLoader(
        directory_path,
        glob="**/*.txt",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"}
    )
    
    documents = loader.load()
    return documents


def load_single_document(file_path: str) -> List[Document]:
    """Load a single text document."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()
    return documents


def create_vector_store(documents: List[Document], 
                       persist_directory: Optional[str] = None) -> Chroma:
    """
    Create and return a Chroma vector store from documents.
    
    Args:
        documents: List of Document objects
        persist_directory: Directory to persist the vector store
    
    Returns:
        Chroma vector store instance
    """
    embeddings = initialize_embeddings()
    text_splitter = create_text_splitter()
    
    # Split documents into chunks
    split_docs = text_splitter.split_documents(documents)
    
    if not split_docs:
        raise ValueError("No documents to index")
    
    # Create vector store
    if persist_directory is None:
        persist_directory = VECTOR_DB_PATH
    
    os.makedirs(persist_directory, exist_ok=True)
    
    vector_store = Chroma.from_documents(
        documents=split_docs,
        embedding=embeddings,
        persist_directory=persist_directory,
        collection_name="data_analysis"
    )
    
    return vector_store


def load_vector_store(persist_directory: Optional[str] = None) -> Chroma:
    """Load an existing Chroma vector store."""
    embeddings = initialize_embeddings()
    
    if persist_directory is None:
        persist_directory = VECTOR_DB_PATH
    
    if not os.path.exists(persist_directory):
        raise ValueError(f"Vector store not found at {persist_directory}")
    
    vector_store = Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings,
        collection_name="data_analysis"
    )
    
    return vector_store


def create_retriever(documents: Optional[List[Document]] = None,
                     use_existing: bool = False,
                     persist_directory: Optional[str] = None):
    """
    Create a retriever for document search.
    
    Args:
        documents: List of Document objects (required if use_existing=False)
        use_existing: Load existing vector store if True
        persist_directory: Directory for persistence
    """
    if use_existing:
        vector_store = load_vector_store(persist_directory)
    else:
        if documents is None:
            raise ValueError("Documents required when creating new vector store")
        vector_store = create_vector_store(documents, persist_directory)
    
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": RETRIEVAL_K}
    )
    
    return retriever


def search_documents(retriever, query: str, k: Optional[int] = None) -> List[Document]:
    """Search for documents similar to a query."""
    if k:
        retriever.search_kwargs = {"k": k}
    
    results = retriever.get_relevant_documents(query)
    return results


def add_documents_to_store(vector_store: Chroma, documents: List[Document]) -> None:
    """Add new documents to an existing vector store."""
    text_splitter = create_text_splitter()
    split_docs = text_splitter.split_documents(documents)
    
    vector_store.add_documents(split_docs)
    vector_store.persist()
