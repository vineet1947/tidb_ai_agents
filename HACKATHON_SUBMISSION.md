# TiDB Hackathon Submission: Financial Research Platform with CrewAI and TiDB Vector Search

## Project Summary

We've built a comprehensive Financial Research and Analysis Platform that leverages CrewAI's multi-agent workflows and TiDB Serverless Vector Search capabilities. This platform enables sophisticated financial analysis through a series of specialized AI agents that work together to gather, analyze, and present financial information.

## Key Features

1. **Multi-step AI Agent Workflows**: Orchestrated sequences of specialized agents that collaborate on complex financial tasks
2. **TiDB Vector Search Integration**: Semantic search capabilities for financial documents and data
3. **Financial Research Capabilities**: Company analysis, portfolio evaluation, and market trend identification
4. **Document Ingestion Pipeline**: Processing and indexing of financial reports, news, and data
5. **RESTful API**: Clean, well-documented endpoints for easy integration

## Technological Implementation (35 points)

### TiDB Serverless & Vector Search Implementation

We've implemented a robust integration with TiDB Serverless, leveraging its vector search capabilities for semantic similarity matching:

- **TiDBVectorStore Class**: A wrapper around LangChain's TiDB Vector Store implementation that handles vector operations
- **OpenAI Embeddings**: Integration with OpenAI's embedding model for high-quality vector representations
- **Singleton Pattern**: Efficient management of the vector store instance throughout the application
- **Metadata Filtering**: Advanced filtering capabilities based on ticker, document type, date, and other attributes
- **MMR Search**: Implementation of Maximal Marginal Relevance search for diverse results

### Code Quality and Structure

The codebase follows best practices for maintainability and extensibility:

- **Layered Architecture**: Clear separation of concerns between data, agent, workflow, and API layers
- **Modular Design**: Well-defined modules with specific responsibilities
- **Comprehensive Error Handling**: Robust error handling and logging throughout the application
- **Environment Configuration**: Secure management of connection strings and API keys
- **Type Annotations**: Extensive use of Python type hints for better code quality

## Quality/Creativity of the Idea (25 points)

### Innovative Approach

Our platform goes beyond simple vector search by implementing a sophisticated multi-agent workflow system:

- **Specialized Financial Agents**: Five distinct agent roles with specific expertise and responsibilities
- **Task Dependencies**: Complex workflows with sequential and parallel task execution
- **Tool Integration**: Custom tools for financial data retrieval and analysis
- **Context Preservation**: Maintaining context across multiple agent interactions

### Real-world Applicability

The platform addresses genuine needs in financial research and analysis:

- **Company Research**: Comprehensive analysis of individual companies
- **Portfolio Analysis**: Evaluation of investment portfolios with recommendations
- **Market Trend Analysis**: Identification of emerging market trends
- **Document Search**: Semantic search across financial documents

## User Experience (20 points)

### API Design

The API is designed for intuitive use and integration:

- **RESTful Endpoints**: Clean, consistent API design following REST principles
- **Pydantic Models**: Strict validation of request and response data
- **Async Support**: Non-blocking operations for better performance
- **Health Checks**: Comprehensive health monitoring

### Examples and Demos

We've provided multiple examples to help users get started:

- **Python Scripts**: Demonstration of API usage for various workflows
- **Jupyter Notebook**: Detailed walkthrough of TiDB Vector Search capabilities
- **Sample Data**: Pre-configured financial data for testing

## Documentation Quality (10 points)

### Comprehensive Documentation

The project includes extensive documentation:

- **System Architecture**: Detailed explanation of all components and their interactions
- **API Reference**: Complete documentation of all endpoints and parameters
- **Setup Guide**: Step-by-step instructions for setting up the system
- **Examples**: Well-documented examples of common use cases
- **Troubleshooting**: Solutions for common issues

### Code Comments and Readability

The codebase is well-commented and readable:

- **Function Docstrings**: Comprehensive documentation of all functions and methods
- **Class Documentation**: Clear explanation of class responsibilities and usage
- **Inline Comments**: Explanations of complex logic and algorithms

## Implementation Details

### Files Created/Modified

1. **TiDB Vector Store Implementation**:
   - `app/models/tidb_vector.py`: Implementation of the TiDB Vector Store class

2. **Services**:
   - `app/services/ingestion_service.py`: Document ingestion pipeline
   - `app/services/search_service.py`: Vector search capabilities
   - `app/services/financial_service.py`: Financial workflow orchestration

3. **Agents and Tasks**:
   - `app/agents/financial_agents.py`: Specialized financial agent definitions
   - `app/tasks/financial_tasks.py`: Task definitions for financial workflows

4. **API Layer**:
   - `app/api/models/financial_models.py`: Pydantic models for financial API
   - `app/api/routes/financial_routes.py`: API endpoints for financial workflows

5. **Documentation and Examples**:
   - `docs/TIDB_VECTOR_SEARCH.md`: Comprehensive documentation of TiDB integration
   - `examples/financial_research_demo.py`: Demo script for financial research
   - `examples/tidb_vector_search_demo.ipynb`: Jupyter notebook tutorial

### Technologies Used

- **TiDB Serverless**: For vector storage and search
- **CrewAI**: For multi-agent workflow orchestration
- **FastAPI**: For API development
- **LangChain**: For vector store integration
- **OpenAI Embeddings**: For generating vector representations
- **Ollama**: For local LLM inference

## Conclusion

Our Financial Research Platform demonstrates the power of combining CrewAI's multi-agent workflows with TiDB Serverless Vector Search capabilities. The result is a sophisticated system that can perform complex financial analysis tasks through the collaboration of specialized AI agents, leveraging both semantic search and structured data analysis.

The platform showcases how TiDB's vector search can be effectively integrated into a real-world application, providing valuable insights for financial research and decision-making. The modular design, comprehensive documentation, and intuitive API make it easy for users to adopt and extend the system for their specific needs.