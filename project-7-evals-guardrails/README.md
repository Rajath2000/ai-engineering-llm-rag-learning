# Project 7: Evals & Guardrails

As AI applications move into production, the biggest challenge is **testing** and **safety**. 

Because LLMs generate highly variable natural language, you can't use standard software tests like `assert response == "Hello World"`. 

Instead, we use two critical techniques:

## 1. Guardrails (Safety)
A Guardrail is a check that sits between the user and your main LLM, or between your main LLM and the user (Output Guardrails).
In this project, we implement a simple **Input Guardrail**. Before sending the user's prompt to the expensive main agent, we send it to a fast, cheap LLM that checks for profanity, jailbreaks, or off-topic requests. If it fails, we block it instantly.

## 2. Evals (Evaluations)
"Evals" is short for Evaluations. It is the process of testing your AI's accuracy and behavior. 
The most popular way to do this is called **"LLM-as-a-Judge"**. 
Instead of hardcoding a test, you write a test where a *second*, smarter LLM (like GPT-4) acts as a grader. It reads the first LLM's response and grades it based on a rubric you provide.

---

## Setup Instructions

1. **Navigate to this folder:**
   ```bash
   cd /Users/rajathmr/Desktop/Learning/ai-engineer-projects/project-7-evals-guardrails
   ```

2. **Set up a Python Virtual Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Add your OpenAI API Key:**
   Open the `.env` file and replace `your_openai_api_key_here` with your actual OpenAI API key.

## How to Run the Guardrail Agent

You can chat with the agent and try to "jailbreak" it or ask it inappropriate things to see the Guardrail in action:

```bash
python agent.py
```

## How to Run the Evals (Automated Testing)

We use the standard Python `pytest` framework to run our evals.

```bash
pytest -s test_agent.py
```

Watch how the "Judge LLM" evaluates the Agent's responses automatically!
