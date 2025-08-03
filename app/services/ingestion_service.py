from models.tidb_vector import get_vector_store
from langchain_community.document_loaders import TextLoader, PyPDFLoader, WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List, Dict, Any, Optional, Union
import os
import logging
import requests
from datetime import datetime

logger = logging.getLogger(__name__)

class IngestionService:
    """Service for ingesting documents into TiDB Vector Store"""
    
    def __init__(self):
        self.vector_store = get_vector_store()
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
    
    async def ingest_text(self, text: str, metadata: Optional[Dict[str, Any]] = None) -> List[str]:
        """
        Ingest text content into the vector store
        
        Args:
            text: Text content to ingest
            metadata: Optional metadata for the document
            
        Returns:
            List of document IDs
        """
        # Add default metadata if not provided
        if metadata is None:
            metadata = {
                "source": "direct_input",
                "created_at": datetime.now().isoformat()
            }
        
        # Split text into chunks
        chunks = self.text_splitter.split_text(text)
        
        # Create metadata for each chunk
        metadatas = []
        for i, chunk in enumerate(chunks):
            chunk_metadata = metadata.copy()
            chunk_metadata["chunk_index"] = i
            chunk_metadata["chunk_count"] = len(chunks)
            metadatas.append(chunk_metadata)
        
        # Add chunks to vector store
        return self.vector_store.add_texts(texts=chunks, metadatas=metadatas)
    
    async def ingest_file(self, file_path: str, metadata: Optional[Dict[str, Any]] = None) -> List[str]:
        """
        Ingest a file into the vector store
        
        Args:
            file_path: Path to the file
            metadata: Optional metadata for the document
            
        Returns:
            List of document IDs
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Add default metadata if not provided
        if metadata is None:
            metadata = {
                "source": file_path,
                "filename": os.path.basename(file_path),
                "created_at": datetime.now().isoformat()
            }
        
        # Load document based on file type
        file_extension = os.path.splitext(file_path)[1].lower()
        
        if file_extension == ".pdf":
            loader = PyPDFLoader(file_path)
        elif file_extension in [".txt", ".md", ".csv", ".json"]:
            loader = TextLoader(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")
        
        # Load and split documents
        documents = loader.load()
        split_documents = self.text_splitter.split_documents(documents)
        
        # Add custom metadata to each document
        for i, doc in enumerate(split_documents):
            doc.metadata.update(metadata)
            doc.metadata["chunk_index"] = i
            doc.metadata["chunk_count"] = len(split_documents)
        
        # Add documents to vector store
        return self.vector_store.add_documents(documents=split_documents)
    
    async def ingest_url(self, url: str, metadata: Optional[Dict[str, Any]] = None) -> List[str]:
        """
        Ingest content from a URL into the vector store
        
        Args:
            url: URL to ingest
            metadata: Optional metadata for the document
            
        Returns:
            List of document IDs
        """
        # Validate URL
        try:
            response = requests.head(url)
            response.raise_for_status()
        except Exception as e:
            raise ValueError(f"Invalid URL or unable to access: {url}. Error: {str(e)}")
        
        # Add default metadata if not provided
        if metadata is None:
            metadata = {
                "source": url,
                "created_at": datetime.now().isoformat()
            }
        
        # Load and split documents
        loader = WebBaseLoader(url)
        documents = loader.load()
        split_documents = self.text_splitter.split_documents(documents)
        
        # Add custom metadata to each document
        for i, doc in enumerate(split_documents):
            doc.metadata.update(metadata)
            doc.metadata["chunk_index"] = i
            doc.metadata["chunk_count"] = len(split_documents)
        
        # Add documents to vector store
        return self.vector_store.add_documents(documents=split_documents)
    
    async def ingest_financial_data(self, 
                                  ticker: str, 
                                  data_type: str, 
                                  content: str,
                                  source: str,
                                  metadata: Optional[Dict[str, Any]] = None) -> List[str]:
        """
        Ingest financial data for a specific company
        
        Args:
            ticker: Company ticker symbol
            data_type: Type of financial data (e.g., "earnings_report", "sec_filing", "news")
            content: Text content to ingest
            source: Source of the data
            metadata: Optional additional metadata
            
        Returns:
            List of document IDs
        """
        # Create comprehensive metadata
        financial_metadata = {
            "ticker": ticker,
            "data_type": data_type,
            "source": source,
            "created_at": datetime.now().isoformat()
        }
        
        # Add additional metadata if provided
        if metadata:
            financial_metadata.update(metadata)
        
        # Ingest the content
        return await self.ingest_text(content, financial_metadata)

# Global service instance
ingestion_service = IngestionService()