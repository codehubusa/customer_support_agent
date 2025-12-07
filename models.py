"""Data models for the customer support agent."""

from typing import TypedDict


class State(TypedDict):
    """State object for customer support workflow."""
    query: str
    category: str
    sentiment: str
    response: str
