from crewai import Agent
from langchain.tools import Tool
from typing import List, Dict, Any, Optional
from services.search_service import search_service
from services.ingestion_service import ingestion_service
from models.ollama_llm import create_qwen_llm, create_deepseek_llm
import json
import logging

logger = logging.getLogger(__name__)

# Initialize LLMs
qwen_llm = create_qwen_llm()
deepseek_llm = create_deepseek_llm()

# Create tools for agents
def create_search_tool():
    """Create a tool for searching financial data"""
    async def search_financial_data(query: str, ticker: Optional[str] = None):
        """Search for financial information in the vector database"""
        results = await search_service.search_financial_data(query=query, ticker=ticker, k=5)
        return json.dumps([{"content": r["content"], "source": r["metadata"].get("source", "unknown")} for r in results])
    
    return Tool.from_function(
        func=search_financial_data,
        name="search_financial_data",
        description="Search for financial information in the vector database. Provide a query and optionally a ticker symbol."
    )

def create_ingest_tool():
    """Create a tool for ingesting financial data"""
    async def ingest_financial_data(ticker: str, data_type: str, content: str, source: str):
        """Ingest financial data into the vector database"""
        doc_ids = await ingestion_service.ingest_financial_data(
            ticker=ticker,
            data_type=data_type,
            content=content,
            source=source
        )
        return f"Successfully ingested {len(doc_ids)} document chunks for {ticker}"
    
    return Tool.from_function(
        func=ingest_financial_data,
        name="ingest_financial_data",
        description="Ingest financial data into the vector database. Provide ticker, data_type, content, and source."
    )

# Create financial research agents
def create_financial_analyst_agent() -> Agent:
    """Create a financial analyst agent"""
    return Agent(
        role="Financial Analyst",
        goal="Analyze financial data and provide insights on company performance and market trends",
        backstory="""You are an expert financial analyst with years of experience in evaluating 
        companies and market trends. You have a deep understanding of financial statements, 
        economic indicators, and industry dynamics. Your analysis is highly valued by investors 
        and financial institutions.""",
        verbose=True,
        llm=deepseek_llm,
        tools=[create_search_tool()]
    )

def create_investment_advisor_agent() -> Agent:
    """Create an investment advisor agent"""
    return Agent(
        role="Investment Advisor",
        goal="Provide investment recommendations based on financial analysis and market trends",
        backstory="""You are a seasoned investment advisor who helps clients make informed 
        investment decisions. You have a track record of identifying promising investment 
        opportunities and managing risk effectively. Your advice is based on thorough research 
        and a deep understanding of market dynamics.""",
        verbose=True,
        llm=qwen_llm,
        tools=[create_search_tool()]
    )

def create_data_researcher_agent() -> Agent:
    """Create a data researcher agent"""
    return Agent(
        role="Financial Data Researcher",
        goal="Gather and organize financial data from various sources",
        backstory="""You are a meticulous financial data researcher who excels at finding and 
        organizing relevant financial information. You know how to navigate financial databases, 
        SEC filings, earnings reports, and news sources to extract valuable data. Your work 
        provides the foundation for financial analysis and investment decisions.""",
        verbose=True,
        llm=qwen_llm,
        tools=[create_search_tool(), create_ingest_tool()]
    )

def create_market_analyst_agent() -> Agent:
    """Create a market analyst agent"""
    return Agent(
        role="Market Analyst",
        goal="Analyze market trends, sector performance, and macroeconomic factors",
        backstory="""You are an experienced market analyst who specializes in identifying 
        market trends and understanding macroeconomic factors. You have a keen eye for spotting 
        emerging patterns and shifts in market sentiment. Your analysis helps investors 
        understand the broader context of their investment decisions.""",
        verbose=True,
        llm=deepseek_llm,
        tools=[create_search_tool()]
    )

def create_risk_assessor_agent() -> Agent:
    """Create a risk assessor agent"""
    return Agent(
        role="Risk Assessor",
        goal="Evaluate investment risks and provide risk mitigation strategies",
        backstory="""You are a risk assessment specialist with expertise in identifying and 
        quantifying investment risks. You understand various risk factors including market risk, 
        credit risk, liquidity risk, and operational risk. Your insights help investors make 
        decisions with a clear understanding of potential downsides and how to mitigate them.""",
        verbose=True,
        llm=deepseek_llm,
        tools=[create_search_tool()]
    )

# Create agent instances
financial_analyst = create_financial_analyst_agent()
investment_advisor = create_investment_advisor_agent()
data_researcher = create_data_researcher_agent()
market_analyst = create_market_analyst_agent()
risk_assessor = create_risk_assessor_agent()