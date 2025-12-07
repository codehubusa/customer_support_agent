"""Main agent module for processing customer support queries."""

from typing import Dict
from workflow import app


def run_customer_support(query: str) -> Dict[str, str]:
    """Process a customer query through the LangGraph workflow.
    
    This is the main entry point for processing customer support queries.
    It invokes the compiled workflow and returns the results.
    
    Args:
        query (str): The customer's query
        
    Returns:
        Dict[str, str]: A dictionary containing:
            - category: The classified category (Technical, Billing, General)
            - sentiment: The analyzed sentiment (Positive, Neutral, Negative)
            - response: The generated support response
    """
    results = app.invoke({"query": query})
    return {
        "category": results["category"],
        "sentiment": results["sentiment"],
        "response": results["response"]
    }
