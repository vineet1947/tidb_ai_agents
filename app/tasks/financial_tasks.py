from crewai import Task
from typing import List, Dict, Any, Optional
from agents.financial_agents import (
    financial_analyst,
    investment_advisor,
    data_researcher,
    market_analyst,
    risk_assessor
)
import logging

logger = logging.getLogger(__name__)

def create_data_gathering_task(ticker: str, context: Optional[str] = None) -> Task:
    """Create a task for gathering financial data"""
    return Task(
        description=f"""Research and gather comprehensive financial data for {ticker}. 
        This should include recent earnings reports, key financial metrics, news, and analyst opinions.
        {context if context else ''}""",
        agent=data_researcher,
        expected_output="A comprehensive collection of financial data including earnings, metrics, and news",
        async_execution=True
    )

def create_financial_analysis_task(ticker: str, context: Optional[str] = None) -> Task:
    """Create a task for financial analysis"""
    return Task(
        description=f"""Analyze the financial performance of {ticker} based on the gathered data. 
        Evaluate revenue growth, profitability, debt levels, cash flow, and other key financial indicators.
        Identify strengths and weaknesses in the company's financial position.
        {context if context else ''}""",
        agent=financial_analyst,
        expected_output="A detailed financial analysis with insights on company performance",
        context=[]
    )

def create_market_analysis_task(ticker: str, context: Optional[str] = None) -> Task:
    """Create a task for market analysis"""
    return Task(
        description=f"""Analyze the market position and competitive landscape for {ticker}. 
        Evaluate industry trends, market share, competitive advantages, and potential threats.
        Consider macroeconomic factors that might impact the company's performance.
        {context if context else ''}""",
        agent=market_analyst,
        expected_output="A comprehensive market analysis with insights on industry position and trends",
        context=[]
    )

def create_risk_assessment_task(ticker: str, context: Optional[str] = None) -> Task:
    """Create a task for risk assessment"""
    return Task(
        description=f"""Assess the investment risks associated with {ticker}. 
        Identify potential risks including market risks, financial risks, operational risks, and regulatory risks.
        Evaluate the severity and likelihood of each risk factor.
        Suggest risk mitigation strategies where applicable.
        {context if context else ''}""",
        agent=risk_assessor,
        expected_output="A comprehensive risk assessment with mitigation strategies",
        context=[]
    )

def create_investment_recommendation_task(ticker: str, context: Optional[str] = None) -> Task:
    """Create a task for investment recommendation"""
    return Task(
        description=f"""Based on the financial analysis, market analysis, and risk assessment, 
        provide an investment recommendation for {ticker}. 
        Consider the company's valuation, growth prospects, risks, and potential returns.
        Provide a clear recommendation (Buy, Hold, or Sell) with supporting rationale.
        Include a target price range if applicable.
        {context if context else ''}""",
        agent=investment_advisor,
        expected_output="A well-reasoned investment recommendation with supporting analysis",
        context=[]
    )

def create_portfolio_analysis_task(tickers: List[str], context: Optional[str] = None) -> Task:
    """Create a task for portfolio analysis"""
    tickers_str = ", ".join(tickers)
    return Task(
        description=f"""Analyze the portfolio consisting of the following stocks: {tickers_str}. 
        Evaluate the portfolio's diversification, risk profile, expected returns, and potential correlations.
        Identify any concentration risks or imbalances in the portfolio.
        Suggest potential adjustments to optimize the portfolio's risk-return profile.
        {context if context else ''}""",
        agent=investment_advisor,
        expected_output="A comprehensive portfolio analysis with optimization recommendations",
        context=[]
    )

def create_market_trend_analysis_task(sector: str, context: Optional[str] = None) -> Task:
    """Create a task for market trend analysis"""
    return Task(
        description=f"""Analyze current market trends in the {sector} sector. 
        Identify emerging trends, sector rotation patterns, and potential investment opportunities.
        Evaluate the impact of macroeconomic factors on the sector.
        Highlight top-performing companies and potential undervalued opportunities.
        {context if context else ''}""",
        agent=market_analyst,
        expected_output="A comprehensive analysis of market trends with investment implications",
        context=[]
    )

def create_financial_research_workflow_tasks(ticker: str) -> List[Task]:
    """Create a complete financial research workflow for a single company"""
    # Create the tasks
    data_task = create_data_gathering_task(ticker)
    financial_task = create_financial_analysis_task(ticker)
    market_task = create_market_analysis_task(ticker)
    risk_task = create_risk_assessment_task(ticker)
    recommendation_task = create_investment_recommendation_task(ticker)
    
    # Set up task dependencies
    financial_task.context = [data_task]
    market_task.context = [data_task]
    risk_task.context = [financial_task, market_task]
    recommendation_task.context = [financial_task, market_task, risk_task]
    
    return [data_task, financial_task, market_task, risk_task, recommendation_task]

def create_portfolio_analysis_workflow_tasks(tickers: List[str]) -> List[Task]:
    """Create a portfolio analysis workflow"""
    # Create individual company analysis tasks
    all_tasks = []
    company_recommendation_tasks = []
    
    for ticker in tickers:
        company_tasks = create_financial_research_workflow_tasks(ticker)
        all_tasks.extend(company_tasks)
        # The last task in company_tasks is the recommendation task
        company_recommendation_tasks.append(company_tasks[-1])
    
    # Create portfolio analysis task
    portfolio_task = create_portfolio_analysis_task(tickers)
    portfolio_task.context = company_recommendation_tasks
    
    all_tasks.append(portfolio_task)
    return all_tasks

def create_market_trend_workflow_tasks(sector: str, top_tickers: List[str]) -> List[Task]:
    """Create a market trend analysis workflow"""
    # Create sector trend analysis task
    trend_task = create_market_trend_analysis_task(sector)
    
    # Create analysis tasks for top companies in the sector
    company_tasks = []
    for ticker in top_tickers:
        ticker_tasks = create_financial_research_workflow_tasks(ticker)
        company_tasks.extend(ticker_tasks)
    
    # Set up dependencies
    for task in company_tasks:
        if isinstance(task.context, list) and len(task.context) > 0:
            task.context.append(trend_task)
    
    all_tasks = [trend_task] + company_tasks
    return all_tasks