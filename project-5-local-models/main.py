from openai import OpenAI

# The secret to using Ollama with standard OpenAI code is simply 
# changing the base_url to point to your local machine!
# No API key is actually sent, but the library requires the argument.
client = OpenAI(
    base_url='http://localhost:11434/v1',
    api_key='ollama', 
)

def chat_with_local_model():
    print("Welcome to your local, private AI! (Running entirely on your Mac)")
    print("Type 'exit' to quit.\n")
    
    # We'll use Llama 3 for this example. 
    # Make sure you ran `ollama run llama3` in your terminal first!
    model_name = "llama3"
    
    messages = [
        {"role": "system", "content": "You are a helpful, smart assistant. Keep your answers concise."}
    ]
    
    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                break
                
            messages.append({"role": "user", "content": user_input})
            
            print(f"[{model_name} is typing...]")
            
            # We can stream the response so it feels faster locally
            stream = client.chat.completions.create(
                model=model_name,
                messages=messages,
                stream=True,
            )
            
            print("AI: ", end="", flush=True)
            full_response = ""
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    print(content, end="", flush=True)
                    full_response += content
            
            print("\n")
            
            # Save assistant response to history
            messages.append({"role": "assistant", "content": full_response})
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("\n⚠️  Did you forget to start Ollama or download the model?")
            print("Please open a separate terminal and run: `ollama run llama3`")
            break

if __name__ == "__main__":
    chat_with_local_model()
