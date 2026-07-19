import os
import sys
from dotenv import load_dotenv

# 1. Try to import Phoenix and OpenInference Instrumentation
try:
    import phoenix as px
    from openinference.instrumentation.openai import OpenAIInstrumentor
    PHOENIX_AVAILABLE = True
except ImportError:
    PHOENIX_AVAILABLE = False
    print("⚠️ Phoenix is not installed. Observability dashboard will be disabled.")

from openai import OpenAI
load_dotenv()

# 2. Launch the Phoenix Observability Server locally!
if PHOENIX_AVAILABLE:
    print("🚀 Starting Phoenix Observability Server...")
    session = px.launch_app()
    print(f"📊 View your AI Traces at: {session.url}\n")

    # 3. Instrument the OpenAI client so that EVERY call is automatically tracked!
    OpenAIInstrumentor().instrument()

client = OpenAI(
    base_url='http://localhost:11434/v1',
    api_key='ollama'
)

def simulate_app_traffic():
    """Simulates a user chatting with the bot, doing multiple interactions."""
    print("Simulating user interactions...")
    
    # Interaction 1
    print("Sending Prompt 1...")
    client.chat.completions.create(
        model="llama3.1",
        messages=[{"role": "user", "content": "What is the capital of France?"}],
        temperature=0.0
    )
    
    # Interaction 2
    print("Sending Prompt 2...")
    client.chat.completions.create(
        model="llama3.1",
        messages=[{"role": "user", "content": "Write a 2 sentence poem about a smart toaster."}],
        temperature=0.7
    )
    
    print("\n✅ Simulation complete! Go look at your dashboard!")

if __name__ == "__main__":
    simulate_app_traffic()
    
    # Keep the script running so you can view the dashboard
    input("\nPress Enter to shut down the server and exit...")
