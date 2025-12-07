"""Handler nodes for generating support responses."""

from langchain_core.prompts import ChatPromptTemplate
from models import State
from llm_service import llm


def handle_technical(state: State) -> State:
    """Provide a technical support response to the query.
    
    Args:
        state (State): The current state object containing the query
        
    Returns:
        State: Updated state with response field populated
    """
    prompt = ChatPromptTemplate.from_template(
        "Provide a technical support response to the following query: {query}"
    )
    chain = prompt | llm
    response = chain.invoke({"query": state["query"]}).content
    return {"response": response}


def handle_billing(state: State) -> State:
    """Provide a billing support response to the query.
    
    Args:
        state (State): The current state object containing the query
        
    Returns:
        State: Updated state with response field populated
    """
    prompt = ChatPromptTemplate.from_template(
        "Provide a billing support response to the following query: {query}"
    )
    chain = prompt | llm
    response = chain.invoke({"query": state["query"]}).content
    return {"response": response}


def handle_general(state: State) -> State:
    """Provide a general support response to the query.
    
    Args:
        state (State): The current state object containing the query
        
    Returns:
        State: Updated state with response field populated
    """
    prompt = ChatPromptTemplate.from_template(
        "Provide a general support response to the following query: {query}"
    )
    chain = prompt | llm
    response = chain.invoke({"query": state["query"]}).content
    return {"response": response}


def escalate(state: State) -> State:
    """Escalate the query to a human agent due to negative sentiment.
    
    Args:
        state (State): The current state object
        
    Returns:
        State: Updated state with escalation message
    """
    return {
        "response": "This query has been escalated to a human agent due to its negative sentiment."
    }
