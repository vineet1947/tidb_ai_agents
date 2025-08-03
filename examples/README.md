# Examples for CrewAI with TiDB Vector Search

This directory contains example scripts and notebooks that demonstrate how to use the CrewAI agents with TiDB Vector Search capabilities.

## Available Examples

### 1. Financial Research Demo

`financial_research_demo.py` demonstrates how to use the financial research API endpoints to perform company research, portfolio analysis, and market trend analysis.

**Features demonstrated:**
- Health check for the financial service
- Ingestion of financial documents into TiDB Vector Store
- Company research using CrewAI agents
- Portfolio analysis across multiple companies
- Market trend analysis for specific sectors
- Vector search for financial data with filtering

**Usage:**
```bash
python financial_research_demo.py
```

### 2. Research Workflow Demo

`research_workflow_demo.py` demonstrates how to use the research workflow API endpoints to perform research on various topics using the CrewAI agents.

**Features demonstrated:**
- Health check for the API service
- Retrieving available Ollama models
- Synchronous research workflow execution
- Asynchronous research with status checking

**Usage:**
```bash
python research_workflow_demo.py
```

### 3. TiDB Vector Search Demo (Jupyter Notebook)

`tidb_vector_search_demo.ipynb` is a Jupyter notebook that provides a detailed walkthrough of TiDB Vector Search capabilities with CrewAI for financial data analysis.

**Features demonstrated:**
- Connecting to TiDB Serverless database
- Initializing the vector store
- Ingesting financial documents with metadata
- Performing various types of vector similarity searches:
  - Basic similarity search
  - Filtered search by ticker
  - Diverse search using Maximal Marginal Relevance (MMR)
  - Filtered search by document type
- Creating and running a CrewAI workflow using the vector store
- Visualizing the results

**Usage:**
```bash
jupyter notebook tidb_vector_search_demo.ipynb
```

## Prerequisites

Before running these examples, make sure you have:

1. Set up your environment variables in the `.env` file at the project root:
   - `TIDB_CONNECTION_STRING`: Your TiDB Serverless connection string
   - `OPENAI_API_KEY`: Your OpenAI API key for embeddings generation

2. Installed the required dependencies:
   ```bash
   pip install -r ../requirements.txt
   ```

3. For the Jupyter notebook example, you'll need additional dependencies:
   ```bash
   pip install jupyter matplotlib pandas numpy
   ```

4. Started the FastAPI server (for API-based examples):
   ```bash
   cd ..
   python run_server.py
   ```

## Notes

- These examples are designed to work with the FastAPI server running locally on port 8000.
- The Jupyter notebook can be run independently of the FastAPI server, as it directly uses the project modules.
- Sample data is included in the examples for demonstration purposes. In a real-world scenario, you would use your own data.