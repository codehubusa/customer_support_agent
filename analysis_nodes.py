"""Analysis nodes for query categorization and sentiment analysis."""

from langchain_core.prompts import ChatPromptTemplate
from models import State
from llm_service import llm


def categorize(state: State) -> State:
    """Categorize the customer query into Technical, Billing, or General.
    
    Args:
        state (State): The current state object containing the query
        
    Returns:
        State: Updated state with category field populated
    """
    prompt = ChatPromptTemplate.from_template(
        "Categorize the following customer query into one of these categories: "
        "Technical, Billing, General. Query: {query}"
    )
    chain = prompt | llm
    category = chain.invoke({"query": state["query"]}).content
    return {"category": category}


def analyze_sentiment(state: State) -> State:
    """Analyze the sentiment of the customer query as Positive, Neutral, or Negative.
    
    Args:
        state (State): The current state object containing the query
        
    Returns:
        State: Updated state with sentiment field populated
    """
    prompt = ChatPromptTemplate.from_template(
        "Analyze the sentiment of the following customer query. "
        "Respond with either 'Positive', 'Neutral', or 'Negative'. Query: {query}"
    )
    chain = prompt | llm
    sentiment = chain.invoke({"query": state["query"]}).content
    return {"sentiment": sentiment}
