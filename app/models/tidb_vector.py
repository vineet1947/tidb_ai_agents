from langchain_community.vectorstores import TiDBVectorStore
from langchain_openai import OpenAIEmbeddings
from typing import List, Dict, Any, Optional
import os
import logging

logger = logging.getLogger(__name__)

class TiDBVectorStore:
    """TiDB Vector Store for document storage and retrieval"""
    
    def __init__(self, 
                 connection_string: str = None,
                 api_key: str = None,
                 embedding_model: str = "text-embedding-3-small",
                 table_name: str = "financial_documents",
                 distance_strategy: str = "cosine"):
        """
        Initialize the TiDB Vector Store
        
        Args:
            connection_string: TiDB connection string
            api_key: OpenAI API key for embeddings
            embedding_model: OpenAI embedding model to use
            table_name: Name of the table to store vectors
            distance_strategy: Distance strategy (cosine or l2)
        """
        # Use provided values or environment variables
        self.connection_string = connection_string or os.environ.get("TIDB_CONNECTION_STRING")
        api_key = api_key or os.environ.get("OPENAI_API_KEY")
        
        if not self.connection_string:
            raise ValueError("TiDB connection string must be provided or set as TIDB_CONNECTION_STRING environment variable")
        
        if not api_key:
            raise ValueError("OpenAI API key must be provided or set as OPENAI_API_KEY environment variable")
        
        # Initialize OpenAI embeddings
        self.embeddings = OpenAIEmbeddings(
            model=embedding_model,
            openai_api_key=api_key
        )
        
        # Initialize TiDB Vector Store
        try:
            self.vector_store = TiDBVectorStore.from_existing_index(
                embedding=self.embeddings,
                table_name=table_name,
                connection_string=self.connection_string,
                distance_strategy=distance_strategy
            )
            logger.info(f"Connected to existing TiDB Vector Store table: {table_name}")
        except Exception as e:
            logger.info(f"Creating new TiDB Vector Store table: {table_name}")
            self.vector_store = TiDBVectorStore(
                embedding=self.embeddings,
                table_name=table_name,
                connection_string=self.connection_string,
                distance_strategy=distance_strategy
            )
    
    def add_texts(self, texts: List[str], metadatas: Optional[List[Dict[str, Any]]] = None) -> List[str]:
        """
        Add texts to the vector store
        
        Args:
            texts: List of text strings to add
            metadatas: Optional list of metadata dictionaries
            
        Returns:
            List of document IDs
        """
        return self.vector_store.add_texts(texts=texts, metadatas=metadatas)
    
    def add_documents(self, documents: List[Any]) -> List[str]:
        """
        Add LangChain documents to the vector store
        
        Args:
            documents: List of LangChain Document objects
            
        Returns:
            List of document IDs
        """
        return self.vector_store.add_documents(documents=documents)
    
    def similarity_search(self, query: str, k: int = 5) -> List[Any]:
        """
        Search for similar documents
        
        Args:
            query: Query string
            k: Number of results to return
            
        Returns:
            List of similar documents
        """
        return self.vector_store.similarity_search(query=query, k=k)
    
    def similarity_search_with_score(self, query: str, k: int = 5) -> List[tuple]:
        """
        Search for similar documents with similarity scores
        
        Args:
            query: Query string
            k: Number of results to return
            
        Returns:
            List of (document, score) tuples
        """
        return self.vector_store.similarity_search_with_score(query=query, k=k)
    
    def max_marginal_relevance_search(self, query: str, k: int = 5, fetch_k: int = 20, lambda_mult: float = 0.5) -> List[Any]:
        """
        Search with maximal marginal relevance to ensure diversity in results
        
        Args:
            query: Query string
            k: Number of results to return
            fetch_k: Number of documents to fetch before filtering
            lambda_mult: Diversity parameter (0 = max diversity, 1 = max relevance)
            
        Returns:
            List of documents
        """
        return self.vector_store.max_marginal_relevance_search(
            query=query,
            k=k,
            fetch_k=fetch_k,
            lambda_mult=lambda_mult
        )

# Global instance for convenience
tidb_vector_store = None

def initialize_vector_store(connection_string: str = None, api_key: str = None) -> TiDBVectorStore:
    """
    Initialize the global TiDB Vector Store instance
    
    Args:
        connection_string: TiDB connection string
        api_key: OpenAI API key
        
    Returns:
        Initialized TiDBVectorStore instance
    """
    global tidb_vector_store
    tidb_vector_store = TiDBVectorStore(connection_string=connection_string, api_key=api_key)
    return tidb_vector_store

def get_vector_store() -> TiDBVectorStore:
    """
    Get the global TiDB Vector Store instance
    
    Returns:
        TiDBVectorStore instance
    """
    global tidb_vector_store
    if tidb_vector_store is None:
        tidb_vector_store = initialize_vector_store()
    return tidb_vector_store