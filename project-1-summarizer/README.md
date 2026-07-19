# Project 1: Smart Content Summarizer

This project is part of the AI Engineer Roadmap. It demonstrates how to build a FastAPI application that integrates with the OpenAI API and enforces structured JSON output using Pydantic.

## Setup Instructions

1. **Navigate to this folder:**
   ```bash
   cd /Users/rajathmr/Desktop/Learning/ai-engineer-projects/project-1-summarizer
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

5. **Run the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```

6. **Test the API:**
   Open your browser and go to the interactive API docs:
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   
   From there, you can easily test the `/summarize` endpoint by clicking "Try it out" and pasting some text!
