# Project 3: RAG (Retrieval-Augmented Generation)

This project demonstrates how to build a basic RAG application using **LangChain** and **ChromaDB**. RAG is one of the most important concepts for an AI Engineer, as it allows you to connect an LLM to your own private data (like PDFs, Notion pages, or codebase) so it can answer questions accurately without hallucinating.

## What this does
1. **Loads** a text file (`sample.txt` - a fictional manual for a Smart Toaster).
2. **Splits** the text into smaller chunks.
3. **Embeds** those chunks using OpenAI's embedding model and stores them in a local Vector Database (ChromaDB).
4. **Retrieves** the most relevant chunks when you ask a question.
5. **Generates** an answer using GPT-4o-mini, constrained *only* to the retrieved context.

## Setup Instructions

1. **Navigate to this folder:**
   ```bash
   cd /Users/rajathmr/Desktop/Learning/ai-engineer-projects/project-3-rag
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
   *(Note: Installing ChromaDB might take a minute as it installs several data-science dependencies).*

4. **Add your OpenAI API Key:**
   Open the `.env` file and replace `your_openai_api_key_here` with your actual OpenAI API key.

## How to Run

Run the script to start the interactive chat:

```bash
python main.py
```

Try asking it questions like:
- "How do I reset the toaster?"
- "Does it have a warranty?"
- "Can it fly?" *(Notice how it will say it doesn't know, because it's restricted to only answer based on the manual!)*
