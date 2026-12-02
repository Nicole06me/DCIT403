
import os
from dotenv import load_dotenv
from litellm import completion

# Load environment variables
load_dotenv()

# Get the model configured for this lab
model = os.getenv("LLM_MODEL")

if not model:
    raise SystemExit("Error: LLM_MODEL is not set in the environment.")

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. Give clear and simple answers."
    },
    {
        "role": "user",
        "content": "Explain what an intelligent agent is in simple English."
    }
]

# Test temperature 0 and temperature 1
for temperature in [0, 1]:
    print(f"\n--- Temperature: {temperature} ---")

    for run in range(1, 4):
        print(f"\nRun {run}:")

        response = completion(
            model=model,
            messages=messages,
            temperature=temperature
        )

        print(response.choices[0].message.content)

        if response.usage:
            print("Token usage:", response.usage)
