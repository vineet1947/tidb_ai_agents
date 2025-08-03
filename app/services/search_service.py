from models.tidb_vector import get_vector_store
from typing import List, Dict, Any, Optional, Union
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class SearchService:
    """Service for searching documents in TiDB Vector Store"""
    
    def __init__(self):
        self.vector_store = get_vector_store()
    
    async def search(self, query: str, k: int = 5, filter_metadata: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """
        Search for documents similar to the query
        
        Args:
            query: Search query
            k: Number of results to return
            filter_metadata: Optional metadata filters
            
        Returns:
            List of document dictionaries with content and metadata
        """
        try:
            # Log search query for analytics
            logger.info(f"Search query: {query}")
            
            # Perform similarity search
            docs_with_scores = self.vector_store.similarity_search_with_score(query=query, k=k)
            
            # Format results
            results = []
            for doc, score in docs_with_scores:
                # Apply metadata filtering if specified
                if filter_metadata and not self._matches_filter(doc.metadata, filter_metadata):
                    continue
                    
                results.append({
                    "content": doc.page_content,
                    "metadata": doc.metadata,
                    "relevance_score": score
                })
            
            return results
        except Exception as e:
            logger.error(f"Error during vector search: {str(e)}")
            raise
    
    async def search_diverse(self, query: str, k: int = 5, filter_metadata: Optional[Dict[str, Any]] = None, lambda_mult: float = 0.5) -> List[Dict[str, Any]]:
        """
        Search for diverse documents similar to the query using maximal marginal relevance
        
        Args:
            query: Search query
            k: Number of results to return
            filter_metadata: Optional metadata filters
            lambda_mult: Diversity parameter (0 = max diversity, 1 = max relevance)
            
        Returns:
            List of document dictionaries with content and metadata
        """
        try:
            # Log search query for analytics
            logger.info(f"Diverse search query: {query}")
            
            # Perform MMR search
            docs = self.vector_store.max_marginal_relevance_search(
                query=query,
                k=k,
                fetch_k=k*3,  # Fetch more docs initially for better diversity
                lambda_mult=lambda_mult
            )
            
            # Format results
            results = []
            for doc in docs:
                # Apply metadata filtering if specified
                if filter_metadata and not self._matches_filter(doc.metadata, filter_metadata):
                    continue
                    
                results.append({
                    "content": doc.page_content,
                    "metadata": doc.metadata
                })
            
            return results
        except Exception as e:
            logger.error(f"Error during diverse vector search: {str(e)}")
            raise
    
    async def search_financial_data(self, 
                                  query: str, 
                                  ticker: Optional[str] = None,
                                  data_types: Optional[List[str]] = None,
                                  date_from: Optional[str] = None,
                                  date_to: Optional[str] = None,
                                  k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for financial data with specific filters
        
        Args:
            query: Search query
            ticker: Optional company ticker symbol to filter by
            data_types: Optional list of data types to include
            date_from: Optional start date (ISO format)
            date_to: Optional end date (ISO format)
            k: Number of results to return
            
        Returns:
            List of document dictionaries with content and metadata
        """
        # Build metadata filter
        filter_metadata = {}
        
        if ticker:
            filter_metadata["ticker"] = ticker
            
        # Log the specialized search
        logger.info(f"Financial search: {query} | Ticker: {ticker} | Types: {data_types}")
        
        # Perform search
        results = await self.search(query=query, k=k, filter_metadata=filter_metadata)
        
        # Apply additional filtering that can't be done at the database level
        filtered_results = []
        for result in results:
            metadata = result["metadata"]
            
            # Filter by data type if specified
            if data_types and "data_type" in metadata:
                if metadata["data_type"] not in data_types:
                    continue
            
            # Filter by date range if specified
            if (date_from or date_to) and "created_at" in metadata:
                doc_date = datetime.fromisoformat(metadata["created_at"])
                
                if date_from:
                    from_date = datetime.fromisoformat(date_from)
                    if doc_date < from_date:
                        continue
                        
                if date_to:
                    to_date = datetime.fromisoformat(date_to)
                    if doc_date > to_date:
                        continue
            
            filtered_results.append(result)
        
        return filtered_results
    
    def _matches_filter(self, metadata: Dict[str, Any], filter_metadata: Dict[str, Any]) -> bool:
        """
        Check if document metadata matches the filter criteria
        
        Args:
            metadata: Document metadata
            filter_metadata: Filter criteria
            
        Returns:
            True if metadata matches all filter criteria, False otherwise
        """
        for key, value in filter_metadata.items():
            if key not in metadata or metadata[key] != value:
                return False
        return True

# Global service instance
search_service = SearchService()