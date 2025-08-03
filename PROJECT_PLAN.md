# Multi-Step AI Agent Workflow with TiDB Serverless Integration

## Project Overview

This project aims to enhance the existing CrewAI-based FastAPI application by integrating TiDB Serverless and its vector search capabilities to create a sophisticated multi-step AI agent workflow. The system will go beyond simple question-answering to provide a comprehensive solution for real-world scenarios.

## Core Concept: Financial Research and Analysis Platform

We will build a Financial Research and Analysis Platform that leverages multiple AI agents to provide comprehensive financial insights, research, and recommendations. This platform will demonstrate the power of multi-step AI workflows in a domain that requires both structured and unstructured data processing.

## System Architecture

### 1. Data Layer
- **TiDB Serverless Database**: Core storage for both structured financial data and vector embeddings
- **Vector Search**: For semantic similarity matching of financial documents and queries
- **Relational Data**: For storing financial metrics, company information, and user data

### 2. Agent Layer
- **Research Analyst**: Enhanced to retrieve information from both web and TiDB vector store
- **Financial Analyst**: New agent to analyze financial data and metrics
- **Investment Advisor**: New agent to provide personalized investment recommendations
- **Report Writer**: Enhanced to create comprehensive financial reports
- **Fact Checker**: New agent to verify financial claims against trusted sources

### 3. Workflow Layer
- **Dynamic Workflow Engine**: Orchestrates different agent combinations based on query type
- **Task Scheduler**: Manages the execution of multi-step workflows
- **Memory System**: Maintains context across multiple interactions

### 4. API Layer
- **FastAPI Endpoints**: Enhanced to support new workflows and data operations
- **Authentication**: Secure access to financial data and personalized insights
- **Monitoring**: Track performance and usage metrics

## Implementation Plan

### Phase 1: TiDB Integration and Data Ingestion (Week 1)

1. **Set up TiDB Serverless**
   - Create TiDB Cloud account and cluster
   - Configure vector search capabilities
   - Establish connection from FastAPI application

2. **Design Database Schema**
   - Create tables for financial documents, metrics, and user data
   - Set up vector embedding storage
   - Implement indexing for efficient search

3. **Build Data Ingestion Pipeline**
   - Develop scrapers for financial news and reports
   - Create processors for SEC filings and earnings reports
   - Implement embedding generation and storage

### Phase 2: Enhanced Agent System (Week 2)

1. **Upgrade Existing Agents**
   - Modify Research Analyst to use vector search
   - Enhance Writer to create financial reports
   - Update Editor for financial content verification

2. **Develop New Specialized Agents**
   - Financial Analyst agent for metrics interpretation
   - Investment Advisor agent for recommendations
   - Fact Checker agent for information verification

3. **Implement Tool Integration**
   - Financial calculator tools
   - Market data API connections
   - Visualization generators for charts and graphs

### Phase 3: Workflow Orchestration (Week 3)

1. **Create Workflow Templates**
   - Company Research workflow
   - Investment Recommendation workflow
   - Market Analysis workflow
   - Portfolio Review workflow

2. **Develop Workflow Engine**
   - Implement dynamic agent selection
   - Create task dependency management
   - Build context preservation system

3. **Add Monitoring and Evaluation**
   - Implement logging for agent actions
   - Create evaluation metrics for workflow quality
   - Build feedback collection system

### Phase 4: API and User Experience (Week 4)

1. **Enhance API Endpoints**
   - Create endpoints for each workflow type
   - Implement progress tracking
   - Add result formatting options

2. **Develop Documentation**
   - API documentation
   - System architecture documentation
   - Usage examples and tutorials

3. **Create Demo Application**
   - Simple web interface for testing workflows
   - Results visualization
   - Workflow customization options

## Key Features and Use Cases

### 1. Comprehensive Company Research

**Workflow:**
1. User submits a company ticker or name
2. Research Analyst retrieves company information from TiDB and web
3. Financial Analyst examines financial metrics and performance
4. Investment Advisor provides outlook and recommendations
5. Report Writer creates a comprehensive research report
6. Fact Checker verifies all claims and data points
7. Final report delivered to user with citations and confidence scores

### 2. Investment Portfolio Analysis

**Workflow:**
1. User submits their investment portfolio
2. Financial Analyst evaluates portfolio performance and metrics
3. Research Analyst gathers recent news about portfolio companies
4. Investment Advisor suggests portfolio adjustments
5. Report Writer creates a portfolio analysis report
6. User receives personalized investment advice with justifications

### 3. Market Trend Analysis

**Workflow:**
1. User requests analysis of a market sector or trend
2. Research Analyst gathers relevant news and reports
3. Financial Analyst examines sector performance metrics
4. Investment Advisor identifies opportunities and risks
5. Report Writer creates a market analysis report
6. User receives comprehensive market insights with supporting data

## Technical Implementation Details

### TiDB Vector Search Integration

```python
# Example of TiDB Vector Search integration
from langchain_community.vectorstores import TiDBVectorStore
from langchain_openai import OpenAIEmbeddings

class FinancialVectorStore:
    def __init__(self, connection_string):
        self.embeddings = OpenAIEmbeddings()
        self.vector_store = TiDBVectorStore(
            connection_string=connection_string,
            embedding=self.embeddings,
            table_name="financial_documents",
            distance_strategy="cosine"
        )
    
    def add_document(self, document, metadata):
        return self.vector_store.add_texts(
            texts=[document],
            metadatas=[metadata]
        )
    
    def search(self, query, k=5):
        return self.vector_store.similarity_search_with_score(query, k=k)
```

### Enhanced Agent System

```python
# Example of enhanced Financial Analyst agent
from crewai import Agent
from models.ollama_llm import create_deepseek_llm

deepseek_llm = create_deepseek_llm()

financial_analyst_agent = Agent(
    role='Financial Analyst',
    goal='Analyze financial data and provide insights on company performance',
    backstory="""You are an expert financial analyst with years of experience in 
    evaluating company performance and financial health. You have a deep understanding 
    of financial statements, metrics, and market trends. You can identify patterns and 
    provide actionable insights based on financial data.""",
    verbose=True,
    allow_delegation=True,
    llm=deepseek_llm,
    tools=[calculate_financial_ratios, analyze_growth_trends, compare_industry_benchmarks]
)
```

### Multi-Step Workflow Orchestration

```python
# Example of a multi-step workflow for company research
from crewai import Crew, Process
from tasks.financial_tasks import create_company_research_workflow_tasks

async def execute_company_research_workflow(ticker: str):
    # Get all required agents
    researcher, financial_analyst, investment_advisor, writer, fact_checker = get_financial_agents()
    
    # Create tasks with dependencies
    tasks = create_company_research_workflow_tasks(
        researcher, financial_analyst, investment_advisor, writer, fact_checker, ticker
    )
    
    # Create crew with process type
    crew = Crew(
        agents=[researcher, financial_analyst, investment_advisor, writer, fact_checker],
        tasks=tasks,
        verbose=True,
        process=Process.sequential  # Can also use Process.hierarchical for more complex workflows
    )
    
    # Execute the crew
    result = crew.kickoff()
    
    return {
        "success": True,
        "result": str(result),
        "ticker": ticker
    }
```

## Evaluation Metrics

1. **Technological Implementation (35 points)**
   - Effective use of TiDB Serverless and Vector Search
   - Quality of agent implementation and tool integration
   - Performance and scalability of the system

2. **Quality/Creativity of the Idea (25 points)**
   - Uniqueness of the financial research platform approach
   - Innovation in workflow orchestration
   - Real-world applicability and value

3. **User Experience (20 points)**
   - Clarity and usefulness of generated reports
   - API design and ease of integration
   - Response time and result quality

4. **Documentation Quality (10 points)**
   - Comprehensive API documentation
   - Clear system architecture explanation
   - Helpful usage examples and tutorials

## Conclusion

This Financial Research and Analysis Platform demonstrates the power of multi-step AI agent workflows combined with TiDB Serverless and vector search capabilities. By orchestrating specialized agents to work together on complex financial tasks, we create a system that goes far beyond simple question-answering to provide comprehensive, verified, and actionable financial insights.

The platform showcases how TiDB's vector search can be leveraged alongside traditional relational data to create a powerful knowledge system that combines the best of both worlds - the semantic understanding of unstructured text and the precise querying of structured financial data.