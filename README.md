# Simple AI Assistant with LangGraph, LangChain, Streamlit, OpenRouter, LangSmith, and Vector DB

This app allows users to interact with an AI assistant powered by LangGraph and LangChain, using the OpenRouter Mistral-7B model. It features memory storage in a vector database and tracks LLM calls with LangSmith.

## Features
- Conversational flow with LangGraph and LangChain
- Streamlit UI for user interaction
- LLM responses from OpenRouter (Mistral-7B)
- LangSmith integration for tracing
- Memory stored in external Vector DB

## Setup

1. Install dependencies:
   ```bash
   pip install streamlit langchain langgraph openrouter langsmith chromadb
   ```

2. Set environment variables for OpenRouter and LangSmith:
   - `OPENROUTER_API_KEY`
   - `LANGSMITH_API_KEY`

3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Files
- `app.py`: Main Streamlit UI and LangGraph integration
- `memory.py`: Vector DB memory management
- `llm_chain.py`: LLM and LangSmith setup

---
