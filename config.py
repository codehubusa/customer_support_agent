"""Configuration module for the customer support agent."""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Model Configuration
MODEL_NAME = "gemini-2.5-flash-lite"

# Supported Categories
CATEGORIES = ["Technical", "Billing", "General"]

# Sentiment Types
SENTIMENTS = ["Positive", "Neutral", "Negative"]
