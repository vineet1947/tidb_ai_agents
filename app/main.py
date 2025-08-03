from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from api.routes import api_router 
import uvicorn
import os
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler"""
    # Startup
    print("🚀 Starting Ollama AI Agents API...")
    print("📚 API Documentation available at: http://localhost:8000/docs")
    
    # Initialize TiDB Vector Store if environment variables are set
    try:
        from models.tidb_vector import initialize_vector_store
        
        tidb_connection_string = os.environ.get("TIDB_CONNECTION_STRING")
        openai_api_key = os.environ.get("OPENAI_API_KEY")
        
        if tidb_connection_string and openai_api_key:
            logger.info("Initializing TiDB Vector Store...")
            initialize_vector_store(
                connection_string=tidb_connection_string,
                api_key=openai_api_key
            )
            logger.info("TiDB Vector Store initialized successfully")
        else:
            logger.warning("TiDB Vector Store initialization skipped: Missing environment variables")
    except Exception as e:
        logger.error(f"Error initializing TiDB Vector Store: {str(e)}")
    
    yield
    
    # Shutdown
    print("🛑 Shutting down Ollama AI Agents API...") 
    
# Create FastAPI app
app = FastAPI(
    title="Ollama AI Agents API",
    description="FastAPI backend for CrewAI agents with Ollama integration",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api/v1")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )