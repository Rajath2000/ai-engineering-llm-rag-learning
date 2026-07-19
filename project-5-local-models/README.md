# Project 5: Local Models & Privacy

This project demonstrates how to run AI models entirely on your own hardware (offline and for free). This is incredibly useful for sensitive data (like medical records or proprietary codebases) where you cannot send data to cloud APIs.

We will use **Ollama**, an amazing open-source tool that lets you run large language models locally.

The best part? Ollama has a built-in API that is 100% compatible with the OpenAI Python library. This means you can easily swap out OpenAI for a local model in any of your previous projects just by changing one line of code!

## Setup Instructions

### 1. Install Ollama
If you don't have Ollama installed on your Mac, download it from [ollama.com](https://ollama.com/download) and install it like a normal Mac application.

### 2. Download a Model
Open a new terminal window and run:
```bash
ollama run llama3
```
*This will download Meta's Llama 3 model (about 4.7GB). It might take a few minutes depending on your internet speed. Once it finishes downloading, you can just exit it by typing `/bye`.*

### 3. Set up the Python Environment
Navigate to this folder and install the requirement (we just need the `openai` library):
```bash
cd /Users/rajathmr/Desktop/Learning/ai-engineer-projects/project-5-local-models
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Run the Local Chatbot!
Run the Python script:
```bash
python main.py
```

Try putting your Mac in Airplane mode (turning off Wi-Fi). You'll notice the AI still works perfectly because it's running 100% on your own CPU/GPU!
