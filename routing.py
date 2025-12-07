"""Routing logic for conditional edges in the workflow."""

from models import State


def route_query(state: State) -> str:
    """Route the query based on its sentiment and category.
    
    Args:
        state (State): The current state object containing sentiment and category
        
    Returns:
        str: The next node to execute
    """
    if state["sentiment"] == "Negative":
        return "escalate"
    elif state["category"] == "Technical":
        return "handle_technical"
    elif state["category"] == "Billing":
        return "handle_billing"
    else:
        return "handle_general"
