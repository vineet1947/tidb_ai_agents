# TiDB Vector Search Integration

## Overview

This document provides detailed information about the TiDB Vector Search integration in the CrewAI-based system. TiDB Serverless Vector Search is a powerful feature that enables semantic search capabilities, allowing the system to find and retrieve information based on meaning rather than exact keyword matches.

## Table of Contents

1. [Architecture](#architecture)
2. [Setup and Configuration](#setup-and-configuration)
3. [Vector Store Implementation](#vector-store-implementation)
4. [Data Ingestion](#data-ingestion)
5. [Search Capabilities](#search-capabilities)
6. [Integration with CrewAI Agents](#integration-with-crewai-agents)
7. [API Endpoints](#api-endpoints)
8. [Examples](#examples)
9. [Best Practices](#best-practices)
10. [Troubleshooting](#troubleshooting)

## Architecture

The TiDB Vector Search integration consists of several components:

1. **TiDB Serverless Database**: A cloud-native, distributed SQL database that provides vector search capabilities.
2. **Vector Store**: A wrapper around TiDB that handles vector embeddings and search operations.
3. **Embedding Model**: OpenAI's embedding model is used to convert text into vector representations.
4. **Ingestion Service**: Handles the processing and storing of documents and data.
5. **Search Service**: Provides methods for querying the vector store.
6. **Financial Agents**: CrewAI agents that use the vector store for research and analysis.
7. **API Layer**: FastAPI endpoints that expose the functionality to clients.

## Setup and Configuration

### Prerequisites

1. **TiDB Serverless Account**: You need a TiDB Serverless account and a database instance.
2. **OpenAI API Key**: Required for generating embeddings.

### Environment Variables

The following environment variables need to be set:

```
# TiDB Serverless Configuration
TIDB_CONNECTION_STRING=mysql://username:password@gateway01.region.prod.aws.tidbcloud.com:4000/database

# OpenAI API Key (for embeddings)
OPENAI_API_KEY=your-api-key
```

### Initialization

The TiDB Vector Store is initialized during application startup in `app/main.py`:

```python
@app.on_event("startup")
async def startup_db_client():
    try:
        # Initialize TiDB Vector Store if environment variables are set
        tidb_conn_string = os.getenv("TIDB_CONNECTION_STRING")
        openai_api_key = os.getenv("OPENAI_API_KEY")
        
        if tidb_conn_string and openai_api_key:
            logging.info("Initializing TiDB Vector Store...")
            initialize_vector_store(tidb_conn_string, openai_api_key)
            logging.info("TiDB Vector Store initialized successfully.")
        else:
            logging.warning("TiDB Vector Store not initialized. Missing environment variables.")
    except Exception as e:
        logging.error(f"Error initializing TiDB Vector Store: {e}")
```

## Vector Store Implementation

The TiDB Vector Store is implemented in `app/models/tidb_vector.py`. It uses the `langchain_community.vectorstores.TiDBVectorStore` class and `langchain_openai.OpenAIEmbeddings` for vector operations.

### Key Components

1. **TiDBVectorStore Class**: Wraps the LangChain TiDB Vector Store implementation.
2. **Singleton Pattern**: The `initialize_vector_store` and `get_vector_store` functions ensure a single instance is used throughout the application.

### Example Usage

```python
from app.models.tidb_vector import initialize_vector_store, get_vector_store

# Initialize the vector store
initialize_vector_store(tidb_conn_string, openai_api_key)

# Get the initialized vector store
vector_store = get_vector_store()

# Add documents
vector_store.add_texts(["Document 1", "Document 2"], metadatas=[{"source": "source1"}, {"source": "source2"}])

# Search
results = vector_store.similarity_search("query", k=3)
```

## Data Ingestion

The `IngestionService` in `app/services/ingestion_service.py` handles the ingestion of various types of data into the vector store.

### Ingestion Methods

1. **ingest_text**: Ingests plain text with optional metadata.
2. **ingest_file**: Ingests content from files (PDF, TXT, MD, CSV, JSON).
3. **ingest_url**: Ingests content from a URL.
4. **ingest_financial_data**: Specialized method for ingesting financial data with specific metadata.

### Example Usage

```python
from app.services.ingestion_service import IngestionService
from app.models.tidb_vector import get_vector_store

# Get the vector store
vector_store = get_vector_store()

# Create ingestion service
ingestion_service = IngestionService(vector_store)

# Ingest financial data
ingestion_service.ingest_financial_data(
    content="Apple Inc. reported record revenue of $123.9 billion...",
    ticker="AAPL",
    document_type="earnings_report",
    source="Q1 2022 Earnings Call",
    date="2022-01-27"
)
```

## Search Capabilities

The `SearchService` in `app/services/search_service.py` provides methods for querying the vector store.

### Search Methods

1. **search**: Basic similarity search.
2. **search_with_score**: Similarity search that returns scores.
3. **search_diverse**: Search using Maximal Marginal Relevance (MMR) for diverse results.
4. **search_financial_data**: Specialized search for financial data with filtering options.

### Example Usage

```python
from app.services.search_service import SearchService
from app.models.tidb_vector import get_vector_store

# Get the vector store
vector_store = get_vector_store()

# Create search service
search_service = SearchService(vector_store)

# Basic search
results = search_service.search("revenue growth", k=3)

# Financial data search with filters
results = search_service.search_financial_data(
    query="revenue growth",
    ticker="AAPL",
    document_type="earnings_report",
    date_range=("2022-01-01", "2022-12-31"),
    k=3
)
```

## Integration with CrewAI Agents

The TiDB Vector Search capabilities are integrated with CrewAI agents in `app/agents/financial_agents.py`. The agents use tools that leverage the vector store for research and analysis.

### Agent Tools

1. **search_financial_data**: Tool for searching financial data in the vector store.
2. **ingest_financial_data**: Tool for ingesting financial data into the vector store.

### Agent Types

1. **Financial Analyst**: Analyzes financial data and company performance.
2. **Investment Advisor**: Provides investment recommendations.
3. **Financial Data Researcher**: Gathers and organizes financial information.
4. **Market Analyst**: Analyzes market trends and sector performance.
5. **Risk Assessor**: Evaluates investment risks and mitigation strategies.

### Example Usage

```python
from app.agents.financial_agents import create_financial_analyst, create_investment_advisor
from app.tasks.financial_tasks import create_financial_analysis_task, create_investment_recommendation_task
from crewai import Crew

# Create agents
financial_analyst = create_financial_analyst()
investment_advisor = create_investment_advisor()

# Create tasks
financial_analysis = create_financial_analysis_task("AAPL", financial_analyst)
investment_recommendation = create_investment_recommendation_task("AAPL", investment_advisor, [financial_analysis])

# Create crew
crew = Crew(
    agents=[financial_analyst, investment_advisor],
    tasks=[financial_analysis, investment_recommendation],
    verbose=True
)

# Run the crew
result = crew.kickoff()
```

## API Endpoints

The TiDB Vector Search capabilities are exposed through FastAPI endpoints in `app/api/routes/financial_routes.py`.

### Available Endpoints

1. **GET /financial/health**: Check the health of the financial service.
2. **POST /financial/company**: Perform company research.
3. **POST /financial/portfolio**: Perform portfolio analysis.
4. **POST /financial/market-trend**: Perform market trend analysis.
5. **POST /financial/ingest**: Ingest financial document.
6. **POST /financial/search**: Search financial data.

### Example API Calls

```bash
# Health check
curl -X GET "http://localhost:8000/api/v1/financial/health"

# Company research
curl -X POST "http://localhost:8000/api/v1/financial/company" \
     -H "Content-Type: application/json" \
     -d '{"ticker": "AAPL"}'

# Financial data search
curl -X POST "http://localhost:8000/api/v1/financial/search" \
     -H "Content-Type: application/json" \
     -d '{"query": "revenue growth", "ticker": "AAPL"}'
```

## Examples

The `examples` directory contains scripts and notebooks that demonstrate the TiDB Vector Search capabilities:

1. **financial_research_demo.py**: Demonstrates the financial research API endpoints.
2. **tidb_vector_search_demo.ipynb**: Jupyter notebook with detailed examples of vector search operations.

See the [Examples README](../examples/README.md) for more information.

## Best Practices

### Performance Optimization

1. **Chunk Size**: Use appropriate chunk sizes when ingesting documents. Smaller chunks (150-500 tokens) work better for precise retrieval, while larger chunks provide more context.
2. **Metadata**: Add rich metadata to documents for better filtering and organization.
3. **MMR Search**: Use Maximal Marginal Relevance search for diverse results when needed.

### Security

1. **Environment Variables**: Store sensitive information like connection strings and API keys in environment variables.
2. **Input Validation**: Validate all input data before ingestion to prevent injection attacks.
3. **Rate Limiting**: Implement rate limiting for API endpoints to prevent abuse.

## Troubleshooting

### Common Issues

1. **Connection Errors**:
   - Verify your TiDB connection string is correct.
   - Check network connectivity to TiDB Serverless.
   - Ensure your TiDB Serverless cluster is running.

2. **OpenAI API Errors**:
   - Verify your OpenAI API key is valid.
   - Check if your OpenAI account has sufficient credits.
   - Handle rate limiting by implementing retries with exponential backoff.

3. **Vector Store Initialization Failures**:
   - Check the application logs for detailed error messages.
   - Verify that the required environment variables are set.
   - Ensure the TiDB database has the necessary permissions and schema.

### Logging

The application uses Python's logging module to log important events and errors. Check the logs for troubleshooting information:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
```

## Conclusion

The TiDB Vector Search integration provides powerful semantic search capabilities to the CrewAI-based system. By leveraging these capabilities, the financial agents can perform more accurate and context-aware research and analysis, leading to better insights and recommendations.