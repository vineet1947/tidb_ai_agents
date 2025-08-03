#!/usr/bin/env python3
"""
Financial Research Demo using TiDB Vector Search

This script demonstrates how to use the financial research API endpoints
to perform company research, portfolio analysis, and market trend analysis.

Requirements:
- Running FastAPI server with TiDB Vector Search integration
- Valid API access to the financial endpoints

Usage:
    python financial_research_demo.py
"""

import requests
import json
import time
from typing import Dict, Any, List, Optional

# Configuration
BASE_URL = "http://localhost:8000/api/v1"
FINANCIAL_BASE = f"{BASE_URL}/financial"


def check_health() -> bool:
    """Check if the financial service is healthy"""
    try:
        response = requests.get(f"{FINANCIAL_BASE}/health")
        data = response.json()
        return data.get("status") == "ok"
    except Exception as e:
        print(f"Health check failed: {e}")
        return False


def ingest_sample_data() -> None:
    """Ingest sample financial data for demonstration"""
    sample_data = [
        {
            "ticker": "AAPL",
            "document_type": "earnings_report",
            "content": """Apple Inc. reported record revenue of $123.9 billion for the quarter ended December 25, 2021, 
            up 11 percent year over year, and quarterly earnings per diluted share of $2.10, up 25 percent year over year. 
            iPhone revenue was $71.6 billion, up 9 percent year over year. Services revenue reached an all-time high of $19.5 billion, 
            up 24 percent year over year. The company's active installed base of devices reached an all-time high across all geographic segments.""",
            "source": "Q1 2022 Earnings Call",
            "date": "2022-01-27"
        },
        {
            "ticker": "MSFT",
            "document_type": "earnings_report",
            "content": """Microsoft Corp. reported revenue of $51.7 billion for the quarter ended December 31, 2021, 
            up 20 percent year over year. Operating income was $22.2 billion, up 24 percent. 
            Net income was $18.8 billion, up 21 percent. Microsoft Cloud revenue was $22.1 billion, up 32 percent year over year. 
            Revenue in Productivity and Business Processes was $15.9 billion, up 19 percent. 
            Revenue in Intelligent Cloud was $18.3 billion, up 26 percent. 
            Revenue in More Personal Computing was $17.5 billion, up 15 percent.""",
            "source": "Q2 FY22 Earnings Call",
            "date": "2022-01-25"
        },
        {
            "ticker": "GOOGL",
            "document_type": "earnings_report",
            "content": """Alphabet Inc. reported revenue of $75.3 billion for the quarter ended December 31, 2021, 
            up 32 percent year over year. Google Search and other advertising revenue was $43.3 billion, up 36 percent year over year. 
            YouTube advertising revenue was $8.6 billion, up 25 percent year over year. 
            Google Cloud revenue was $5.5 billion, up 45 percent year over year. 
            The company reported operating income of $21.9 billion, up 29 percent year over year.""",
            "source": "Q4 2021 Earnings Call",
            "date": "2022-02-01"
        },
        {
            "ticker": "AAPL",
            "document_type": "analyst_report",
            "content": """Apple's services business continues to be a key growth driver, with high margins and recurring revenue. 
            The company's ecosystem of hardware, software, and services creates strong customer loyalty and high switching costs. 
            We expect continued growth in wearables, particularly Apple Watch and AirPods, as Apple expands its health-related features. 
            The company's strong balance sheet and cash flow generation provide flexibility for capital returns and strategic investments.""",
            "source": "Morgan Stanley Research",
            "date": "2022-03-15"
        },
        {
            "ticker": "TSLA",
            "document_type": "earnings_report",
            "content": """Tesla reported total revenue of $17.7 billion for Q4 2021, up 65% year over year. 
            Automotive revenue was $15.97 billion, up 71% year over year. 
            Automotive gross margin was 30.6%, up from 24.1% in the same quarter last year. 
            The company delivered 308,650 vehicles in Q4, up 71% year over year. 
            Full year deliveries reached 936,172 vehicles, up 87% from 2020. 
            Energy generation and storage revenue was $688 million, down 8% year over year.""",
            "source": "Q4 2021 Earnings Call",
            "date": "2022-01-26"
        }
    ]
    
    for data in sample_data:
        try:
            response = requests.post(f"{FINANCIAL_BASE}/ingest", json=data)
            if response.status_code == 200:
                print(f"Successfully ingested {data['ticker']} {data['document_type']}")
            else:
                print(f"Failed to ingest {data['ticker']} {data['document_type']}: {response.text}")
        except Exception as e:
            print(f"Error ingesting data: {e}")


def company_research(ticker: str) -> Dict[str, Any]:
    """Perform company research for a given ticker"""
    try:
        data = {"ticker": ticker}
        response = requests.post(f"{FINANCIAL_BASE}/company", json=data)
        return response.json()
    except Exception as e:
        print(f"Company research failed: {e}")
        return {"error": str(e)}


def portfolio_analysis(tickers: List[str]) -> Dict[str, Any]:
    """Perform portfolio analysis for a list of tickers"""
    try:
        data = {"tickers": tickers}
        response = requests.post(f"{FINANCIAL_BASE}/portfolio", json=data)
        return response.json()
    except Exception as e:
        print(f"Portfolio analysis failed: {e}")
        return {"error": str(e)}


def market_trend_analysis(sector: str, time_period: str) -> Dict[str, Any]:
    """Perform market trend analysis for a specific sector"""
    try:
        data = {"sector": sector, "time_period": time_period}
        response = requests.post(f"{FINANCIAL_BASE}/market-trend", json=data)
        return response.json()
    except Exception as e:
        print(f"Market trend analysis failed: {e}")
        return {"error": str(e)}


def search_financial_data(query: str, ticker: Optional[str] = None) -> Dict[str, Any]:
    """Search for financial data using vector search"""
    try:
        data = {"query": query}
        if ticker:
            data["ticker"] = ticker
        response = requests.post(f"{FINANCIAL_BASE}/search", json=data)
        return response.json()
    except Exception as e:
        print(f"Financial data search failed: {e}")
        return {"error": str(e)}


def pretty_print(data: Dict[str, Any]) -> None:
    """Print JSON data in a readable format"""
    print(json.dumps(data, indent=2))


def main():
    """Main function to demonstrate financial research capabilities"""
    print("\n=== Financial Research Demo ===\n")
    
    # Check health
    print("Checking financial service health...")
    if not check_health():
        print("Financial service is not healthy. Exiting.")
        return
    print("Financial service is healthy!\n")
    
    # Ingest sample data
    print("Ingesting sample financial data...")
    ingest_sample_data()
    print("Sample data ingestion complete!\n")
    
    # Allow time for data to be processed
    print("Waiting for data processing...")
    time.sleep(2)
    print("Continuing with demo...\n")
    
    # Company research
    print("=== Company Research ===")
    print("Researching Apple (AAPL)...")
    apple_research = company_research("AAPL")
    if "result" in apple_research:
        print("\nResearch Result:")
        print(apple_research["result"])
    else:
        pretty_print(apple_research)
    print("\n")
    
    # Portfolio analysis
    print("=== Portfolio Analysis ===")
    print("Analyzing portfolio: AAPL, MSFT, GOOGL, TSLA...")
    portfolio = portfolio_analysis(["AAPL", "MSFT", "GOOGL", "TSLA"])
    if "result" in portfolio:
        print("\nAnalysis Result:")
        print(portfolio["result"])
    else:
        pretty_print(portfolio)
    print("\n")
    
    # Market trend analysis
    print("=== Market Trend Analysis ===")
    print("Analyzing technology sector trends for Q1 2022...")
    market_trends = market_trend_analysis("technology", "Q1 2022")
    if "result" in market_trends:
        print("\nTrend Analysis Result:")
        print(market_trends["result"])
    else:
        pretty_print(market_trends)
    print("\n")
    
    # Vector search
    print("=== Vector Search ===")
    print("Searching for 'revenue growth' across all companies...")
    search_results = search_financial_data("revenue growth")
    if "results" in search_results:
        print("\nSearch Results:")
        for i, result in enumerate(search_results["results"], 1):
            print(f"\nResult {i}:")
            print(f"Content: {result.get('content', '')[:150]}...")
            print(f"Ticker: {result.get('metadata', {}).get('ticker', 'N/A')}")
            print(f"Source: {result.get('metadata', {}).get('source', 'N/A')}")
            print(f"Score: {result.get('score', 'N/A')}")
    else:
        pretty_print(search_results)
    print("\n")
    
    # Company-specific search
    print("Searching for 'services revenue' for Apple...")
    apple_search = search_financial_data("services revenue", "AAPL")
    if "results" in apple_search:
        print("\nSearch Results:")
        for i, result in enumerate(apple_search["results"], 1):
            print(f"\nResult {i}:")
            print(f"Content: {result.get('content', '')[:150]}...")
            print(f"Document Type: {result.get('metadata', {}).get('document_type', 'N/A')}")
            print(f"Source: {result.get('metadata', {}).get('source', 'N/A')}")
            print(f"Date: {result.get('metadata', {}).get('date', 'N/A')}")
    else:
        pretty_print(apple_search)
    
    print("\n=== Demo Complete ===\n")


if __name__ == "__main__":
    main()