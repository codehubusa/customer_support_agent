# Customer Support Agent

A LangGraph-based customer support agent integrated with Chainlit for real-time chat interactions.

## Project Structure

```
customer-support-agent/
├── config.py              # Configuration and environment variables
├── models.py              # Data models (State TypedDict)
├── llm_service.py         # LLM initialization and management
├── analysis_nodes.py      # Query analysis nodes (categorization, sentiment)
├── handler_nodes.py       # Response handler nodes (technical, billing, general, escalate)
├── routing.py             # Conditional routing logic
├── workflow.py            # LangGraph workflow creation and compilation
├── agent.py               # Main agent orchestration
├── app.py                 # Chainlit application and UI
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment variables
└── README.md              # This file
```

## Module Descriptions

### config.py
Centralized configuration management for API keys and model settings.

### models.py
Defines the `State` TypedDict that flows through the workflow containing:
- `query`: The user's input question
- `category`: Classified category (Technical, Billing, General)
- `sentiment`: Analyzed sentiment (Positive, Neutral, Negative)
- `response`: The generated response

### llm_service.py
Manages LLM initialization and provides a single instance for use throughout the application.

### analysis_nodes.py
Contains analysis nodes:
- `categorize()`: Classifies queries into categories
- `analyze_sentiment()`: Analyzes query sentiment

### handler_nodes.py
Contains response handler nodes:
- `handle_technical()`: Handles technical support queries
- `handle_billing()`: Handles billing-related queries
- `handle_general()`: Handles general inquiries
- `escalate()`: Escalates negative sentiment queries to human agents

### routing.py
Implements conditional routing logic to determine the next node based on sentiment and category.

### workflow.py
Builds and compiles the LangGraph workflow with all nodes and edges.

### agent.py
Main `run_customer_support()` function that processes queries through the workflow.

### app.py
Chainlit integration with `on_message()` handler for real-time chat.

## Installation

1. Clone or navigate to the project directory
2. Create a `.env` file with your API keys:
   ```
   GEMINI_API_KEY=your_key
   OPENAI_API_KEY=your_key
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running with Chainlit

```bash
chainlit run app.py
```

This starts the Chainlit server at `http://localhost:8000`.

### Programmatic Usage

```python
from agent import run_customer_support

result = run_customer_support("My internet keeps dropping")
print(result)
# Output:
# {
#     'category': 'Technical',
#     'sentiment': 'Negative',
#     'response': 'Technical support response...'
# }
```

## Workflow

```
User Query
    ↓
categorize() → Classify into category
    ↓
analyze_sentiment() → Detect sentiment
    ↓
    ├─→ If Negative → escalate()
    ├─→ If Technical → handle_technical()
    ├─→ If Billing → handle_billing()
    └─→ If General → handle_general()
    ↓
Response to User
```

## Features

- **Modular Design**: Each function is in its own module for easy maintenance
- **Type Safety**: Uses TypedDict for state management
- **Centralized Configuration**: All settings in one place
- **Real-time Chat**: Chainlit integration for interactive support
- **Intelligent Routing**: Routes queries based on sentiment and category
- **Escalation**: Negative sentiment queries automatically escalated

## License

MIT
