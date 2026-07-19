import os
import sys
import json
from dotenv import load_dotenv
from openai import OpenAI
from duckduckgo_search import DDGS

load_dotenv()
if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your_openai_api_key_here":
    print("WARNING: Please set your OPENAI_API_KEY in the .env file")
    sys.exit(1)

client = OpenAI()

# --- 1. Define our Tools (Python Functions) ---

def search_web(query: str) -> str:
    """Searches the web using DuckDuckGo and returns a summary of results."""
    print(f"   [Tool Execution] 🌐 Searching web for: '{query}'")
    try:
        results = DDGS().text(query, max_results=3)
        return json.dumps(results)
    except Exception as e:
        return f"Search failed: {str(e)}"

def get_weather(location: str) -> str:
    """Gets the current weather for a location (Mocked for this example)."""
    print(f"   [Tool Execution] 🌤️ Getting weather for: '{location}'")
    # In a real app, you would call a Weather API like OpenWeatherMap
    return f"The weather in {location} is currently 72°F and sunny."

# Mapping tool names to actual Python functions
AVAILABLE_TOOLS = {
    "search_web": search_web,
    "get_weather": get_weather,
}

# --- 2. Describe the Tools to the LLM (JSON Schema) ---
# This is how the LLM knows what tools exist and what arguments they require

tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the internet for real-time information, news, or facts.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "The search query."}
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather in a given location.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {"type": "string", "description": "The city and state, e.g., San Francisco, CA"}
                },
                "required": ["location"],
            },
        },
    }
]

# --- 3. The Agent Loop ---

def run_agent(user_prompt: str):
    messages = [
        {"role": "system", "content": "You are a helpful Research Assistant. You can search the web for up-to-date information and check the weather. Use your tools when needed to answer the user's request accurately. If you need to search multiple things, you can."},
        {"role": "user", "content": user_prompt}
    ]

    print(f"\n🗣️ User: {user_prompt}")
    
    # Loop to allow the agent to use multiple tools in sequence if needed
    for i in range(5):  # Max 5 iterations to prevent infinite loops (like a real agent)
        print("🤖 Thinking/Planning...")
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools_schema,
            tool_choice="auto",
        )
        
        response_message = response.choices[0].message
        
        # If the LLM didn't call a tool, it means it has formulated its final answer!
        if not response_message.tool_calls:
            print(f"\n✅ Agent: {response_message.content}\n")
            break
            
        # If it DID call a tool, we need to execute it
        # 1. Add the assistant's tool call request to the message history
        messages.append(response_message)  
        
        # 2. Execute the tools (it can request multiple tools at the same time)
        for tool_call in response_message.tool_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments)
            
            # Execute the actual Python function
            function_to_call = AVAILABLE_TOOLS[function_name]
            function_response = function_to_call(**function_args)
            
            # 3. Send the result back to the LLM as a "tool" message
            messages.append(
                {
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": function_response,
                }
            )

if __name__ == "__main__":
    print("Welcome to the Autonomous Research Assistant!")
    print("Try asking it: 'What is the weather in Paris, and what are the top news stories there today?'")
    
    while True:
        try:
            prompt = input("\nAsk something: ")
            if prompt.lower() in ["exit", "quit"]:
                break
            run_agent(prompt)
        except KeyboardInterrupt:
            break
