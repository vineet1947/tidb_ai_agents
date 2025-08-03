# Documentation

This directory contains detailed documentation for the CrewAI with TiDB Vector Search project.

## Available Documentation

### [TiDB Vector Search Integration](./TIDB_VECTOR_SEARCH.md)

Comprehensive documentation about the TiDB Vector Search integration, including:

- Architecture overview
- Setup and configuration
- Vector store implementation
- Data ingestion methods
- Search capabilities
- Integration with CrewAI agents
- API endpoints
- Examples
- Best practices
- Troubleshooting

## Project Structure

The project is organized into the following main components:

1. **API Layer** (`app/api/`): FastAPI routes and Pydantic models for the REST API
2. **Agent Layer** (`app/agents/`): CrewAI agent definitions for research and financial analysis
3. **Task Layer** (`app/tasks/`): Task definitions for CrewAI workflows
4. **Service Layer** (`app/services/`): Business logic for crew orchestration, data ingestion, and search
5. **Model Layer** (`app/models/`): LLM configurations and vector store implementation

## Getting Started

To get started with the project, refer to the main [README.md](../README.md) file in the project root directory.

## Examples

For practical examples of using the system, check the [examples](../examples/) directory, which contains:

- Python scripts demonstrating API usage
- Jupyter notebooks with detailed walkthroughs

## Contributing

If you'd like to contribute to the documentation:

1. Fork the repository
2. Create a new branch for your changes
3. Add or update documentation files
4. Submit a pull request

Please follow these guidelines for documentation:

- Use Markdown format for all documentation files
- Include a table of contents for longer documents
- Use code examples to illustrate concepts
- Keep the documentation up-to-date with code changes