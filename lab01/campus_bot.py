
import os
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion

# Locate project folder
REPO_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(REPO_ROOT / ".env")

# Get model from environment
model = os.getenv("LLM_MODEL")

if not model:
    raise SystemExit("Error: LLM_MODEL is not set. Check your .env file.")

# Load campus facts
facts_path = Path(__file__).resolve().parent / "facts.md"

if not facts_path.exists():
    raise SystemExit("Error: facts.md was not found.")

facts = facts_path.read_text(encoding="utf-8")

# Define the bot's instructions
system_prompt = f"""
You are a helpful Campus Information Bot.

Answer questions using only the campus facts provided below.
Do not invent information or make assumptions.
If the answer is not in the facts, politely say that you do not have that information.

You communicate only through text in the terminal.
You cannot register students, book appointments, change student records,
or access university accounts.

Use previous messages in the conversation when answering follow-up questions.

CAMPUS FACTS:
{facts}
"""

# Start conversation
messages = [{"role": "system", "content": system_prompt}]

print("\n=== CAMPUS INFORMATION BOT ===")
print("Ask me questions about campus. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye!")
        break

    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    try:
        response = completion(
            model=model,
            messages=messages
        )

        answer = response.choices[0].message.content
        print(f"\nBot: {answer}\n")

        messages.append({"role": "assistant", "content": answer})

    except Exception as e:
        print(f"\nError communicating with the AI: {e}\n")
        messages.pop()
