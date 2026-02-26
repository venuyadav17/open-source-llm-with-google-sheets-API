from huggingface_hub import InferenceClient
import os
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
# Using the official client for better routing and reliability
client = InferenceClient(api_key=HF_TOKEN)
MODEL_ID = "meta-llama/Llama-3.2-1B-Instruct"

def generate_response(messages):
    """
    Expects messages in OpenAI format: [{"role": "user", "content": "..."}, ...]
    """
    try:
        print(f"--- Requesting completion for model {MODEL_ID} ---")
        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=messages,
            max_tokens=200,
            temperature=0.7
        )
        
        bot_reply = response.choices[0].message.content
        print(f"--- Bot Reply ---\n{bot_reply}\n---")
        return bot_reply
        
    except Exception as e:
        print(f"Error calling HF API via InferenceClient: {e}")
        return f"Internal Error: {str(e)}"
