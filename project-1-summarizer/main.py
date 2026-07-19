import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(title="Smart Content Summarizer")

# Ensure API key is present
api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key == "your_openai_api_key_here":
    print("WARNING: Please set your OPENAI_API_KEY in the .env file")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# 1. Define the Pydantic model for our API input
class SummaryRequest(BaseModel):
    text: str

# 2. Define the Pydantic model for our structured output
class SummaryResponse(BaseModel):
    title: str
    bullet_points: list[str]
    sentiment: str

@app.post("/summarize", response_model=SummaryResponse)
async def summarize_content(request: SummaryRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
        
    try:
        # Use OpenAI's structured output beta feature to enforce JSON structure matching our Pydantic model
        completion = client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes text. Extract a concise title, 3-5 key bullet points, and the overall sentiment (Positive, Negative, or Neutral)."},
                {"role": "user", "content": f"Please summarize the following text:\n\n{request.text}"}
            ],
            response_format=SummaryResponse,
        )
        
        # The parsed output matches our SummaryResponse Pydantic model
        structured_summary = completion.choices[0].message.parsed
        return structured_summary
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Welcome to the Smart Content Summarizer API! Send a POST request to /summarize."}
