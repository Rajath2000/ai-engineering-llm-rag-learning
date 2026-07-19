import os
import sys
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key or api_key == "your_openai_api_key_here":
    print("WARNING: Please set your OPENAI_API_KEY in the .env file")
    sys.exit(1)

client = OpenAI(api_key=api_key)

def process_audio_to_blog(audio_path: str):
    print(f"🎙️ Step 1: Transcribing {audio_path} using Whisper...")
    with open(audio_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model="whisper-1", 
            file=audio_file
        )
    transcript_text = transcription.text
    print(f"✅ Transcription complete! Length: {len(transcript_text)} characters.\n")
    
    print("✍️ Step 2: Generating a blog post from the transcription...")
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert blog writer. Take the provided raw transcription and turn it into a well-structured, engaging blog post. Use markdown formatting (headings, bullet points, etc.)."},
            {"role": "user", "content": f"Transcription:\n\n{transcript_text}"}
        ]
    )
    blog_post = response.choices[0].message.content
    print("✅ Blog post generated!\n")
    
    print("🎨 Step 3: Generating a thumbnail prompt and image...")
    # First, let GPT generate a good prompt for DALL-E
    prompt_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a prompt engineer. Given the following blog post, create a short, visually descriptive prompt for DALL-E to generate a thumbnail image. The prompt should be self-contained and descriptive."},
            {"role": "user", "content": blog_post}
        ]
    )
    dalle_prompt = prompt_response.choices[0].message.content
    print(f"Generated Image Prompt: {dalle_prompt}\n")
    
    # Generate the image
    image_response = client.images.generate(
        model="dall-e-3",
        prompt=dalle_prompt,
        size="1024x1024",
        quality="standard",
        n=1,
    )
    image_url = image_response.data[0].url
    print("✅ Image generated!\n")
    
    # Download the image
    print("💾 Step 4: Saving files locally...")
    img_data = requests.get(image_url).content
    with open("thumbnail.png", "wb") as handler:
        handler.write(img_data)
        
    with open("blog_post.md", "w") as f:
        f.write(f"![Thumbnail](thumbnail.png)\n\n")
        f.write(blog_post)
        
    print("🎉 All done! Check 'blog_post.md' and 'thumbnail.png' in this directory.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_audio_file>")
        print("Example: python main.py voice_memo.m4a")
        sys.exit(1)
        
    audio_file_path = sys.argv[1]
    
    if not os.path.exists(audio_file_path):
        print(f"Error: Could not find file {audio_file_path}")
        sys.exit(1)
        
    process_audio_to_blog(audio_file_path)
