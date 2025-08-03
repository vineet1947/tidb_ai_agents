#!/usr/bin/env python3
"""
Research Workflow Demo

This script demonstrates how to use the research workflow API endpoints
to perform research on various topics using the CrewAI agents.

Requirements:
- Running FastAPI server with Ollama integration
- Valid API access to the research endpoints

Usage:
    python research_workflow_demo.py
"""

import requests
import json
import time
from typing import Dict, Any, List

# Configuration
BASE_URL = "http://localhost:8000/api/v1"


def check_health() -> bool:
    """Check if the API service is healthy"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        data = response.json()
        return data.get("status") == "ok" and data.get("ollama_status") == "ok"
    except Exception as e:
        print(f"Health check failed: {e}")
        return False


def get_available_models() -> List[str]:
    """Get list of available Ollama models"""
    try:
        response = requests.get(f"{BASE_URL}/models")
        data = response.json()
        return data.get("models", [])
    except Exception as e:
        print(f"Failed to get models: {e}")
        return []


def research_topic(topic: str, model: str = None) -> Dict[str, Any]:
    """Perform research on a given topic"""
    try:
        data = {"topic": topic}
        if model:
            data["model"] = model
        
        print(f"Starting research on: {topic}")
        print("This may take a few minutes...")
        
        response = requests.post(f"{BASE_URL}/research", json=data)
        return response.json()
    except Exception as e:
        print(f"Research failed: {e}")
        return {"error": str(e)}


def async_research_topic(topic: str, model: str = None) -> str:
    """Start an asynchronous research task"""
    try:
        data = {"topic": topic}
        if model:
            data["model"] = model
        
        response = requests.post(f"{BASE_URL}/research/async", json=data)
        result = response.json()
        return result.get("task_id")
    except Exception as e:
        print(f"Async research request failed: {e}")
        return None


def check_async_status(task_id: str) -> Dict[str, Any]:
    """Check the status of an asynchronous research task"""
    try:
        response = requests.get(f"{BASE_URL}/research/status/{task_id}")
        return response.json()
    except Exception as e:
        print(f"Status check failed: {e}")
        return {"error": str(e)}


def pretty_print(data: Dict[str, Any]) -> None:
    """Print JSON data in a readable format"""
    print(json.dumps(data, indent=2))


def main():
    """Main function to demonstrate research workflow capabilities"""
    print("\n=== Research Workflow Demo ===\n")
    
    # Check health
    print("Checking API service health...")
    if not check_health():
        print("API service is not healthy. Exiting.")
        return
    print("API service is healthy!\n")
    
    # Get available models
    print("Getting available models...")
    models = get_available_models()
    if models:
        print("Available models:")
        for model in models:
            print(f"- {model}")
    else:
        print("No models available or failed to retrieve models.")
    print("\n")
    
    # Synchronous research
    print("=== Synchronous Research ===")
    topics = [
        "The impact of artificial intelligence on healthcare",
        "Renewable energy trends in 2024"
    ]
    
    for topic in topics:
        print(f"\nResearching: {topic}")
        result = research_topic(topic)
        if "result" in result:
            print("\nResearch Result:")
            print(result["result"])
        else:
            pretty_print(result)
    
    # Asynchronous research
    print("\n=== Asynchronous Research ===")
    topic = "The future of quantum computing"
    print(f"\nStarting async research on: {topic}")
    
    task_id = async_research_topic(topic)
    if not task_id:
        print("Failed to start async research.")
    else:
        print(f"Task ID: {task_id}")
        print("Checking status every 5 seconds...")
        
        completed = False
        while not completed:
            status = check_async_status(task_id)
            print(f"Status: {status.get('status', 'unknown')}")
            
            if status.get('status') == 'completed':
                completed = True
                print("\nResearch Result:")
                print(status.get('result', 'No result available'))
            elif status.get('status') == 'failed':
                completed = True
                print(f"Research failed: {status.get('error', 'Unknown error')}")
            else:
                time.sleep(5)
    
    print("\n=== Demo Complete ===\n")


if __name__ == "__main__":
    main()