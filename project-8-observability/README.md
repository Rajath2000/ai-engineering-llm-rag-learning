# Project 8: AI Observability (LLMOps)

When you deploy a standard web app, you track metrics like page load time and server crashes. 
When you deploy an AI Agent, you need **AI Observability**. You need to track:
1. **Traces:** Exactly what prompt was sent to the LLM? What did it reply? 
2. **Latency:** How long did the LLM take to answer?
3. **Token Usage & Cost:** How much money did this single conversation cost me in API credits?
4. **Tool Calls:** If an agent used 4 different tools, you want a visual timeline of those exact steps.

## Introducing Arize Phoenix
In this project, we use an open-source tool called **Phoenix**. 
With just 2 lines of code, it intercepts ("instruments") every single API call you make to OpenAI and logs it in a beautiful, local web dashboard.

## Setup Instructions

1. **Navigate to this folder:**
   ```bash
   cd /Users/rajathmr/Desktop/Learning/ai-engineer-projects/project-8-observability
   ```

2. **Set up a Python Virtual Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Add your OpenAI API Key:**
   Open the `.env` file and replace `your_openai_api_key_here` with your actual OpenAI API key.

## How to Run

```bash
python main.py
```

The script will launch a local web server (usually at `http://localhost:6006`). 
**Click the link it generates in the terminal to open your dashboard!** 

You will see a complete breakdown of exactly what prompts were sent, how many tokens they consumed, and how much they cost.
