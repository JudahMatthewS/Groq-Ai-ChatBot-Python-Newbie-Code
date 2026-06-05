
import os
from groq import Groq
import json

client = Groq(
    api_key="",
)

memory = {
    "summary": "No conversation yet."
}

def Judah(prompt):
    global memory

    system_prompt = f"""
You are a friendly chat buddy.

Current memory:
{json.dumps(memory, indent=2)}

Rules:
- Keep replies short and casual.
- Update the summary after every message.
- Output ONLY in this format:

updated_summary ||| chat_reply
"""

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="llama-3.3-70b-versatile"
    )

    response = chat_completion.choices[0].message.content

    try:
        summary, chat = response.split("|||", 1)

        memory["summary"] = summary.strip()

        print("AI:", chat.strip())

        with open("memory.json", "w") as f:
            json.dump(memory, f, indent=4)

    except Exception:
        print("Invalid format:", response)


# Load previous memory
try:
    with open("memory.json", "r") as f:
        memory = json.load(f)
except:
    pass


prompt = ""
while prompt.lower() != "exit":
    prompt = input("User: ")
    Judah(prompt)