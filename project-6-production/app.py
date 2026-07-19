import os
import json
import streamlit as st
from openai import OpenAI
from duckduckgo_search import DDGS
from dotenv import load_dotenv

# --- Setup ---
load_dotenv()
st.set_page_config(page_title="AI Agent", page_icon="🤖")

# --- UI Header ---
st.title("🤖 Autonomous Research Agent")
st.write("Ask me a complex question! I can search the web to find the answer.")

client = OpenAI(
    base_url='http://localhost:11434/v1',
    api_key='ollama'
)

# --- Tools Definition ---
def search_web(query: str) -> str:
    """Searches the web using DuckDuckGo and returns a summary of results."""
    st.toast(f"🔍 Searching web for: '{query}'")
    try:
        results = DDGS().text(query, max_results=3)
        return json.dumps(results)
    except Exception as e:
        return f"Search failed: {str(e)}"

AVAILABLE_TOOLS = {
    "search_web": search_web,
}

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
    }
]

# --- Session State (Chat History) ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful Research Assistant. You can search the web for up-to-date information. Use your tools when needed to answer the user's request accurately."}
    ]

# Display chat history
for message in st.session_state.messages:
    if message["role"] in ["user", "assistant"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# --- Chat Input & Agent Loop ---
if user_prompt := st.chat_input("What is the latest news in AI?"):
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_prompt)
        
    st.session_state.messages.append({"role": "user", "content": user_prompt})

    # Agent Processing Loop
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # Max 5 iterations to prevent infinite loops
        for i in range(5):
            response = client.chat.completions.create(
                model="llama3.1",
                messages=st.session_state.messages,
                tools=tools_schema,
                tool_choice="auto",
            )
            
            response_message = response.choices[0].message
            
            # If no tool calls, the agent has its final answer
            if not response_message.tool_calls:
                final_text = response_message.content
                message_placeholder.markdown(final_text)
                st.session_state.messages.append({"role": "assistant", "content": final_text})
                break
                
            # If a tool is called
            st.session_state.messages.append(response_message)
            
            for tool_call in response_message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                
                # Execute Python tool
                function_to_call = AVAILABLE_TOOLS[function_name]
                function_response = function_to_call(**function_args)
                
                # Send result back to LLM
                st.session_state.messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": function_response,
                })
