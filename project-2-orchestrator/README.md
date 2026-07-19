# Project 2: Multi-Model Orchestrator

This project is part of Phase 1 of the AI Engineer Roadmap. It demonstrates how to chain multiple AI models together in a single automated workflow.

## What this does
1. **Audio to Text (Whisper):** Transcribes an audio file into text.
2. **Text to Blog (GPT-4o-mini):** Converts the raw transcript into a nicely formatted blog post.
3. **Blog to Image Prompt (GPT-4o-mini):** Reads the blog post and creates a descriptive prompt for an image generator.
4. **Prompt to Image (DALL-E 3):** Generates a thumbnail image for the blog post.
5. **Output:** Saves the thumbnail and the blog post as local files.

## Setup Instructions

1. **Navigate to this folder:**
   ```bash
   cd /Users/rajathmr/Desktop/Learning/ai-engineer-projects/project-2-orchestrator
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

You need an audio file to test this. You can easily create one using the **Voice Memos** app on your Mac (which saves as `.m4a`), or any `.mp3` or `.wav` file you have.

Run the script by passing the path to the audio file as an argument:

```bash
python main.py path/to/your/audio_file.m4a
```

Once it finishes, it will create two files in this directory:
- `blog_post.md`
- `thumbnail.png`
