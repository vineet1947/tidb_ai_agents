from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from typing import List, Dict, Any, Optional
from api.models.financial_models import (
    CompanyResearchRequest,
    CompanyResearchResponse,
    PortfolioAnalysisRequest,
    PortfolioAnalysisResponse,
    MarketTrendAnalysisRequest,
    MarketTrendAnalysisResponse,
    DocumentIngestionRequest,
    DocumentIngestionResponse,
    FinancialSearchRequest,
    FinancialSearchResponse,
    FinancialHealthResponse,
    SearchResult
)
from services.financial_service import financial_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/health", response_model=FinancialHealthResponse, tags=["Financial"])
async def get_health():
    """Get the health status of the financial service"""
    try:
        health_status = await financial_service.get_health_status()
        return FinancialHealthResponse(
            success=True,
            status=health_status["status"],
            tidb_available=health_status["tidb_available"],
            error=health_status["error"]
        )
    except Exception as e:
        logger.error(f"Error getting health status: {str(e)}")
        return FinancialHealthResponse(
            success=False,
            status="unhealthy",
            tidb_available=False,
            error=str(e)
        )

@router.post("/company", response_model=CompanyResearchResponse, tags=["Financial"])
async def research_company(request: CompanyResearchRequest):
    """Execute a financial research workflow for a single company"""
    try:
        result = await financial_service.execute_company_research(request.ticker)
        return CompanyResearchResponse(
            success=result["success"],
            ticker=result["ticker"],
            result=result["result"],
            error=result["error"]
        )
    except Exception as e:
        logger.error(f"Error researching company {request.ticker}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/portfolio", response_model=PortfolioAnalysisResponse, tags=["Financial"])
async def analyze_portfolio(request: PortfolioAnalysisRequest):
    """Execute a portfolio analysis workflow"""
    try:
        result = await financial_service.execute_portfolio_analysis(request.tickers)
        return PortfolioAnalysisResponse(
            success=result["success"],
            tickers=result["tickers"],
            result=result["result"],
            error=result["error"]
        )
    except Exception as e:
        logger.error(f"Error analyzing portfolio {request.tickers}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/market-trend", response_model=MarketTrendAnalysisResponse, tags=["Financial"])
async def analyze_market_trend(request: MarketTrendAnalysisRequest):
    """Execute a market trend analysis workflow"""
    try:
        result = await financial_service.execute_market_trend_analysis(
            sector=request.sector,
            top_tickers=request.top_tickers
        )
        return MarketTrendAnalysisResponse(
            success=result["success"],
            sector=result["sector"],
            top_tickers=result["top_tickers"],
            result=result["result"],
            error=result["error"]
        )
    except Exception as e:
        logger.error(f"Error analyzing market trend for {request.sector}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/ingest", response_model=DocumentIngestionResponse, tags=["Financial"])
async def ingest_document(request: DocumentIngestionRequest):
    """Ingest a financial document into the vector store"""
    try:
        result = await financial_service.ingest_financial_document(
            ticker=request.ticker,
            document_type=request.document_type,
            content=request.content,
            source=request.source
        )
        return DocumentIngestionResponse(
            success=result["success"],
            ticker=result["ticker"],
            document_type=result["document_type"],
            document_ids=result["document_ids"],
            chunk_count=result["chunk_count"],
            error=result["error"]
        )
    except Exception as e:
        logger.error(f"Error ingesting document for {request.ticker}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/search", response_model=FinancialSearchResponse, tags=["Financial"])
async def search_financial_data(request: FinancialSearchRequest):
    """Search for financial data in the vector store"""
    try:
        result = await financial_service.search_financial_data(
            query=request.query,
            ticker=request.ticker,
            data_types=request.data_types
        )
        
        # Convert search results to response model format
        search_results = None
        if result["results"]:
            search_results = [
                SearchResult(
                    content=item["content"],
                    metadata=item["metadata"],
                    relevance_score=item.get("relevance_score")
                ) for item in result["results"]
            ]
        
        return FinancialSearchResponse(
            success=result["success"],
            query=result["query"],
            ticker=result["ticker"],
            data_types=result["data_types"],
            results=search_results,
            result_count=result["result_count"],
            error=result["error"]
        )
    except Exception as e:
        logger.error(f"Error searching financial data: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Background task endpoints for long-running operations
@router.post("/company/async", response_model=dict, tags=["Financial"])
async def research_company_async(request: CompanyResearchRequest, background_tasks: BackgroundTasks):
    """Execute a financial research workflow for a single company asynchronously"""
    try:
        # Add the task to background tasks
        task_id = f"company_research_{request.ticker}_{int(datetime.now().timestamp())}"
        background_tasks.add_task(
            financial_service.execute_company_research,
            request.ticker
        )
        
        return {
            "success": True,
            "task_id": task_id,
            "message": f"Company research for {request.ticker} started in the background"
        }
    except Exception as e:
        logger.error(f"Error starting async company research for {request.ticker}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/portfolio/async", response_model=dict, tags=["Financial"])
async def analyze_portfolio_async(request: PortfolioAnalysisRequest, background_tasks: BackgroundTasks):
    """Execute a portfolio analysis workflow asynchronously"""
    try:
        # Add the task to background tasks
        tickers_str = "_".join(request.tickers)
        task_id = f"portfolio_analysis_{tickers_str}_{int(datetime.now().timestamp())}"
        background_tasks.add_task(
            financial_service.execute_portfolio_analysis,
            request.tickers
        )
        
        return {
            "success": True,
            "task_id": task_id,
            "message": f"Portfolio analysis for {request.tickers} started in the background"
        }
    except Exception as e:
        logger.error(f"Error starting async portfolio analysis for {request.tickers}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/market-trend/async", response_model=dict, tags=["Financial"])
async def analyze_market_trend_async(request: MarketTrendAnalysisRequest, background_tasks: BackgroundTasks):
    """Execute a market trend analysis workflow asynchronously"""
    try:
        # Add the task to background tasks
        task_id = f"market_trend_{request.sector}_{int(datetime.now().timestamp())}"
        background_tasks.add_task(
            financial_service.execute_market_trend_analysis,
            request.sector,
            request.top_tickers
        )
        
        return {
            "success": True,
            "task_id": task_id,
            "message": f"Market trend analysis for {request.sector} started in the background"
        }
    except Exception as e:
        logger.error(f"Error starting async market trend analysis for {request.sector}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))