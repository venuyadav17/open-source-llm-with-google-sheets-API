from huggingface_hub import InferenceClient
import os
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
# Using the official client
client = InferenceClient(api_key=HF_TOKEN)

def query(text):
    # Using chat completion format
    response = client.chat.completions.create(
        model="meta-llama/Llama-3.2-1B-Instruct",
        messages=[{"role": "user", "content": text}],
        max_tokens=100
    )
    return response.choices[0].message.content

try:
    print("Sending request via InferenceClient...")
    reply = query("Hello, how are you?")
    print(f"Reply: {reply}")
except Exception as e:
    print(f"Error: {e}")
