"""Chainlit application for the customer support agent."""

import chainlit as cl
from agent import run_customer_support


@cl.on_message
async def on_message(message: cl.Message):
    """Handle incoming messages from Chainlit.
    
    This function processes customer queries through the support agent
    and sends the response back to the user.
    
    Args:
        message (cl.Message): The incoming message from the user
    """
    # Get the user's query
    user_query = message.content
    
    # Process the query through the customer support agent
    result = run_customer_support(user_query)
    
    # Format the response
    response_text = f"""
**Category:** {result['category'].strip()}
**Sentiment:** {result['sentiment'].strip()}

**Response:**
{result['response'].strip()}
"""
    
    # Send the response back to the user
    await cl.Message(content=response_text).send()


@cl.on_chat_start
async def on_chat_start():
    """Initialize the chat session."""
    await cl.Message(
        content="Welcome to the Customer Support Agent! Please describe your issue or question."
    ).send()
