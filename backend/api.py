from huggingface_hub import InferenceClient
import os

client = InferenceClient(
    api_key=os.getenv("HF_TOKEN")
)

def generate_response(prompt):
    response = client.chat.completions.create(
        model="meta-llama/Llama-3.1-8B-Instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=200
    )
    return response.choices[0].message.content