
import os
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion

from tools import calculator, wiki_lookup


REPO_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(REPO_ROOT / ".env")

model = os.getenv("LLM_MODEL")

if not model:
    raise SystemExit("Error: LLM_MODEL is not set. Check your Codespaces environment.")


SYSTEM_PROMPT = """
You are a ReAct agent that follows a strict text-based format.

IMPORTANT:
- Do not call functions or use native tool calling.
- Do not generate JSON tool calls.
- You must respond using plain text only.
- The only available actions are calculator, wiki_lookup, and finish.

For every step, output exactly these three lines:
Thought: <brief reasoning about what to do next>
Action: calculator | wiki_lookup | finish
Action Input: <input for the selected action>

Use calculator for arithmetic.
For calculator, Action Input must be a normal mathematical expression, e.g. 12 * 7.
Use wiki_lookup for factual topic summaries.
Use finish when you have enough information.
For finish, put your final answer in Action Input.

Do not add extra text before or after these three lines.
"""


def parse_response(response):
    """Extract Thought, Action, and Action Input from the model response."""
    thought = ""
    action = ""
    action_input = ""

    for line in response.splitlines():
        if line.startswith("Thought:"):
            thought = line[len("Thought:"):].strip()
        elif line.startswith("Action:"):
            action = line[len("Action:"):].strip()
        elif line.startswith("Action Input:"):
            action_input = line[len("Action Input:"):].strip()

    if action not in {"calculator", "wiki_lookup", "finish"} or not action_input:
        return None

    return thought, action, action_input


def run_agent(question, max_steps=6):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    for step in range(max_steps):
        response = completion(
            model=model,
            messages=messages,
            temperature=0,
            max_tokens=300,
        )

        model_output = response.choices[0].message.content or ""
        parsed = parse_response(model_output)

        print(f"\n--- Step {step + 1} ---")
        print(model_output)

        if parsed is None:
            observation = "Error: Could not parse the response. Use the required three-line format."
        else:
            thought, action, action_input = parsed

            if action == "finish":
                return action_input

            if action == "calculator":
                observation = calculator(action_input)
            elif action == "wiki_lookup":
                observation = wiki_lookup(action_input)
            else:
                observation = f"Error: Unknown tool '{action}'."

        print(f"Observation: {observation}")

        messages.append({"role": "assistant", "content": model_output})
        messages.append({
            "role": "user",
            "content": f"Observation: {observation}\nContinue using the required format.",
        })

    return "I could not finish within the step limit."


if __name__ == "__main__":
    question = input("Ask a question: ")
    answer = run_agent(question)
    print("\nFinal answer:", answer)
