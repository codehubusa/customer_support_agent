"""Workflow module for building and compiling the LangGraph."""

from langgraph.graph import StateGraph, END
from models import State
from analysis_nodes import categorize, analyze_sentiment
from handler_nodes import handle_technical, handle_billing, handle_general, escalate
from routing import route_query


def create_workflow():
    """Create and configure the LangGraph workflow.
    
    Returns:
        CompiledStateGraph: The compiled workflow graph
    """
    # Create the graph
    workflow = StateGraph(State)

    # Add analysis nodes
    workflow.add_node("categorize", categorize)
    workflow.add_node("analyze_sentiment", analyze_sentiment)

    # Add handler nodes
    workflow.add_node("handle_technical", handle_technical)
    workflow.add_node("handle_billing", handle_billing)
    workflow.add_node("handle_general", handle_general)
    workflow.add_node("escalate", escalate)

    # Add edges
    workflow.add_edge("categorize", "analyze_sentiment")
    workflow.add_conditional_edges(
        "analyze_sentiment",
        route_query,
        {
            "handle_technical": "handle_technical",
            "handle_billing": "handle_billing",
            "handle_general": "handle_general",
            "escalate": "escalate"
        }
    )

    # Add terminal edges
    workflow.add_edge("handle_technical", END)
    workflow.add_edge("handle_billing", END)
    workflow.add_edge("handle_general", END)
    workflow.add_edge("escalate", END)

    # Set entry point
    workflow.set_entry_point("categorize")

    # Compile the graph
    return workflow.compile()


# Initialize the compiled app
app = create_workflow()
