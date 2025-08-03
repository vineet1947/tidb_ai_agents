from crewai import Crew, Process
from typing import List, Dict, Any, Optional, Union
from tasks.financial_tasks import (
    create_financial_research_workflow_tasks,
    create_portfolio_analysis_workflow_tasks,
    create_market_trend_workflow_tasks
)
from models.tidb_vector import get_vector_store, initialize_vector_store
from services.search_service import search_service
from services.ingestion_service import ingestion_service
import logging
import asyncio
import os

logger = logging.getLogger(__name__)

class FinancialService:
    """Service for orchestrating financial research workflows"""
    
    def __init__(self):
        # Ensure TiDB Vector Store is initialized
        self._initialize_vector_store()
    
    def _initialize_vector_store(self):
        """Initialize TiDB Vector Store if not already initialized"""
        try:
            connection_string = os.environ.get("TIDB_CONNECTION_STRING")
            api_key = os.environ.get("OPENAI_API_KEY")
            
            if not connection_string or not api_key:
                logger.warning("TiDB connection string or OpenAI API key not set in environment variables")
                return
            
            initialize_vector_store(connection_string=connection_string, api_key=api_key)
            logger.info("TiDB Vector Store initialized successfully")
        except Exception as e:
            logger.error(f"Error initializing TiDB Vector Store: {str(e)}")
    
    async def execute_company_research(self, ticker: str) -> Dict[str, Any]:
        """Execute a financial research workflow for a single company"""
        try:
            # Create tasks for the workflow
            tasks = create_financial_research_workflow_tasks(ticker)
            
            # Create and run the crew
            crew = Crew(
                tasks=tasks,
                process=Process.sequential,
                verbose=True
            )
            
            # Execute the workflow
            result = crew.kickoff()
            
            # Process and return the result
            return {
                "ticker": ticker,
                "success": True,
                "result": result,
                "error": None
            }
        except Exception as e:
            logger.error(f"Error executing company research for {ticker}: {str(e)}")
            return {
                "ticker": ticker,
                "success": False,
                "result": None,
                "error": str(e)
            }
    
    async def execute_portfolio_analysis(self, tickers: List[str]) -> Dict[str, Any]:
        """Execute a portfolio analysis workflow"""
        try:
            # Create tasks for the workflow
            tasks = create_portfolio_analysis_workflow_tasks(tickers)
            
            # Create and run the crew
            crew = Crew(
                tasks=tasks,
                process=Process.sequential,
                verbose=True
            )
            
            # Execute the workflow
            result = crew.kickoff()
            
            # Process and return the result
            return {
                "tickers": tickers,
                "success": True,
                "result": result,
                "error": None
            }
        except Exception as e:
            logger.error(f"Error executing portfolio analysis for {tickers}: {str(e)}")
            return {
                "tickers": tickers,
                "success": False,
                "result": None,
                "error": str(e)
            }
    
    async def execute_market_trend_analysis(self, sector: str, top_tickers: Optional[List[str]] = None) -> Dict[str, Any]:
        """Execute a market trend analysis workflow"""
        try:
            # Use default top tickers if not provided
            if not top_tickers:
                # These would ideally come from a market data API
                sector_tickers = {
                    "technology": ["AAPL", "MSFT", "GOOGL"],
                    "healthcare": ["JNJ", "PFE", "UNH"],
                    "finance": ["JPM", "BAC", "GS"],
                    "consumer": ["AMZN", "WMT", "PG"],
                    "energy": ["XOM", "CVX", "COP"]
                }
                top_tickers = sector_tickers.get(sector.lower(), ["AAPL", "MSFT", "GOOGL"])[:3]
            
            # Create tasks for the workflow
            tasks = create_market_trend_workflow_tasks(sector, top_tickers)
            
            # Create and run the crew
            crew = Crew(
                tasks=tasks,
                process=Process.sequential,
                verbose=True
            )
            
            # Execute the workflow
            result = crew.kickoff()
            
            # Process and return the result
            return {
                "sector": sector,
                "top_tickers": top_tickers,
                "success": True,
                "result": result,
                "error": None
            }
        except Exception as e:
            logger.error(f"Error executing market trend analysis for {sector}: {str(e)}")
            return {
                "sector": sector,
                "top_tickers": top_tickers,
                "success": False,
                "result": None,
                "error": str(e)
            }
    
    async def ingest_financial_document(self, ticker: str, document_type: str, content: str, source: str) -> Dict[str, Any]:
        """Ingest a financial document into the vector store"""
        try:
            # Ingest the document
            doc_ids = await ingestion_service.ingest_financial_data(
                ticker=ticker,
                data_type=document_type,
                content=content,
                source=source
            )
            
            return {
                "ticker": ticker,
                "document_type": document_type,
                "success": True,
                "document_ids": doc_ids,
                "chunk_count": len(doc_ids),
                "error": None
            }
        except Exception as e:
            logger.error(f"Error ingesting financial document for {ticker}: {str(e)}")
            return {
                "ticker": ticker,
                "document_type": document_type,
                "success": False,
                "document_ids": None,
                "chunk_count": 0,
                "error": str(e)
            }
    
    async def search_financial_data(self, query: str, ticker: Optional[str] = None, data_types: Optional[List[str]] = None) -> Dict[str, Any]:
        """Search for financial data in the vector store"""
        try:
            # Search for relevant documents
            results = await search_service.search_financial_data(
                query=query,
                ticker=ticker,
                data_types=data_types,
                k=10
            )
            
            return {
                "query": query,
                "ticker": ticker,
                "data_types": data_types,
                "success": True,
                "results": results,
                "result_count": len(results),
                "error": None
            }
        except Exception as e:
            logger.error(f"Error searching financial data: {str(e)}")
            return {
                "query": query,
                "ticker": ticker,
                "data_types": data_types,
                "success": False,
                "results": None,
                "result_count": 0,
                "error": str(e)
            }
    
    async def get_health_status(self) -> Dict[str, Any]:
        """Get the health status of the financial service"""
        try:
            # Check if TiDB Vector Store is initialized
            vector_store = get_vector_store()
            tidb_available = vector_store is not None
            
            return {
                "status": "healthy" if tidb_available else "degraded",
                "tidb_available": tidb_available,
                "error": None
            }
        except Exception as e:
            logger.error(f"Error getting health status: {str(e)}")
            return {
                "status": "unhealthy",
                "tidb_available": False,
                "error": str(e)
            }

# Global service instance
financial_service = FinancialService()