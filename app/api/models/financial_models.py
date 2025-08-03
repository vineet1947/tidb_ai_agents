from pydantic import BaseModel, Field, validator
from typing import List, Dict, Any, Optional, Union
from datetime import datetime

# Request Models
class CompanyResearchRequest(BaseModel):
    """Request model for company research"""
    ticker: str = Field(..., description="Company ticker symbol (e.g., AAPL, MSFT)")
    context: Optional[str] = Field(None, description="Additional context for the research")

class PortfolioAnalysisRequest(BaseModel):
    """Request model for portfolio analysis"""
    tickers: List[str] = Field(..., description="List of company ticker symbols")
    context: Optional[str] = Field(None, description="Additional context for the analysis")
    
    @validator('tickers')
    def validate_tickers(cls, v):
        if not v or len(v) == 0:
            raise ValueError("At least one ticker must be provided")
        if len(v) > 10:
            raise ValueError("Maximum of 10 tickers allowed for portfolio analysis")
        return v

class MarketTrendAnalysisRequest(BaseModel):
    """Request model for market trend analysis"""
    sector: str = Field(..., description="Market sector (e.g., technology, healthcare)")
    top_tickers: Optional[List[str]] = Field(None, description="Optional list of top tickers in the sector")
    context: Optional[str] = Field(None, description="Additional context for the analysis")

class DocumentIngestionRequest(BaseModel):
    """Request model for document ingestion"""
    ticker: str = Field(..., description="Company ticker symbol")
    document_type: str = Field(..., description="Type of document (e.g., earnings_report, sec_filing, news)")
    content: str = Field(..., description="Document content")
    source: str = Field(..., description="Source of the document")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata for the document")

class FinancialSearchRequest(BaseModel):
    """Request model for financial data search"""
    query: str = Field(..., description="Search query")
    ticker: Optional[str] = Field(None, description="Optional company ticker symbol to filter by")
    data_types: Optional[List[str]] = Field(None, description="Optional list of data types to include")
    date_from: Optional[str] = Field(None, description="Optional start date (ISO format)")
    date_to: Optional[str] = Field(None, description="Optional end date (ISO format)")

# Response Models
class BaseResponse(BaseModel):
    """Base response model"""
    success: bool = Field(..., description="Whether the request was successful")
    error: Optional[str] = Field(None, description="Error message if the request failed")
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat(), description="Timestamp of the response")

class CompanyResearchResponse(BaseResponse):
    """Response model for company research"""
    ticker: str = Field(..., description="Company ticker symbol")
    result: Optional[str] = Field(None, description="Research result")

class PortfolioAnalysisResponse(BaseResponse):
    """Response model for portfolio analysis"""
    tickers: List[str] = Field(..., description="List of company ticker symbols")
    result: Optional[str] = Field(None, description="Analysis result")

class MarketTrendAnalysisResponse(BaseResponse):
    """Response model for market trend analysis"""
    sector: str = Field(..., description="Market sector")
    top_tickers: List[str] = Field(..., description="List of top tickers in the sector")
    result: Optional[str] = Field(None, description="Analysis result")

class DocumentIngestionResponse(BaseResponse):
    """Response model for document ingestion"""
    ticker: str = Field(..., description="Company ticker symbol")
    document_type: str = Field(..., description="Type of document")
    document_ids: Optional[List[str]] = Field(None, description="List of document IDs")
    chunk_count: int = Field(0, description="Number of document chunks ingested")

class SearchResult(BaseModel):
    """Model for a single search result"""
    content: str = Field(..., description="Document content")
    metadata: Dict[str, Any] = Field(..., description="Document metadata")
    relevance_score: Optional[float] = Field(None, description="Relevance score")

class FinancialSearchResponse(BaseResponse):
    """Response model for financial data search"""
    query: str = Field(..., description="Search query")
    ticker: Optional[str] = Field(None, description="Company ticker symbol filter")
    data_types: Optional[List[str]] = Field(None, description="Data types filter")
    results: Optional[List[SearchResult]] = Field(None, description="Search results")
    result_count: int = Field(0, description="Number of search results")

class FinancialHealthResponse(BaseResponse):
    """Response model for financial service health check"""
    status: str = Field(..., description="Service status (healthy, degraded, unhealthy)")
    tidb_available: bool = Field(..., description="Whether TiDB is available")