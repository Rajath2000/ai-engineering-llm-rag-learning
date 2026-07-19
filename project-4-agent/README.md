# Project 4: Autonomous Research Assistant (AI Agents & Tool Calling)

This project demonstrates **Tool Calling** (also known as Function Calling). This is the core mechanism that turns a standard chatbot into an **Agent**.

Instead of just predicting the next word, we provide the LLM with a list of "Tools" (like web search, API calls, database queries). The LLM can decide *when* it needs to use a tool, generate the correct arguments for it, and then read the tool's output to formulate a final answer.

## What this does
1. Gives the LLM two tools: `search_web` (using DuckDuckGo) and `get_weather` (mocked).
2. Uses an "Agent Loop" pattern. The LLM thinks, decides to call a tool, we run the Python code, feed the result back to the LLM, and it loops until it has a final answer.

## Setup Instructions

1. **Navigate to this folder:**
   ```bash
   cd /Users/rajathmr/Desktop/Learning/ai-engineer-projects/project-4-agent
   ```

2. **Set up a Python Virtual Environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your OpenAI API Key:**
   Open the `.env` file and replace `your_openai_api_key_here` with your actual OpenAI API key.

## How to Run

Run the script to start the Agent loop:

```bash
python main.py
```

Try asking it complex questions that require both tools, or require searching the web for current events:
- *"What is the weather in Tokyo, and what is the latest news happening there today?"*
- *"Who won the most recent Super Bowl and who was the MVP?"* (It will search the web for this, since it might be outside its training data depending on the model cutoff).
