
import json
import os
from pathlib import Path

with open("results.json", "r", encoding="utf-8") as file:
    results = json.load(file)

prompt = f"""
CONTEXT:
Croma omnichannel sales analysis of web, app and marketplace data.

ROLE:
You are a careful business data analyst.

ACTION:
Prepare a concise business note for Meera Iyer using only the
results below. Do not invent facts or causes.

FORMAT:
Use these headings in this exact order:
Decision:
Evidence:
What I rejected:
Next Monday:
Biggest risk:

Then answer:
1. Which number should not be trusted and what check is needed?
2. If app_resend rows were kept, by how many INR crore would app
   net revenue be overstated?
3. What cannot the data tell us?

Keep the note under 400 words. Keep each final answer under 100 words.
Use INR and crore units clearly.

TONE:
Professional, clear, concise and cautious. Avoid unsupported
causal wording.

RESULTS.JSON:
{json.dumps(results, indent=2)}
"""

Path("ai").mkdir(exist_ok=True)
Path("ai/prompt.txt").write_text(prompt, encoding="utf-8")

mode = os.getenv("LLM_MODE", "fake").lower()

if mode == "real":
    import requests

    headers = {
        "Authorization": f"Bearer {os.getenv('LLM_API_KEY', 'YOUR_API_KEY')}",
        "Content-Type": "application/json"
    }

    body = {
        "model": os.getenv("LLM_MODEL", "YOUR_MODEL"),
        "messages": [{"role": "user", "content": prompt}]
    }

    url = os.getenv("LLM_API_URL", "YOUR_API_URL")

    response = requests.post(
        url, headers=headers, json=body, timeout=60
    )
    response.raise_for_status()
    reply = response.json()

else:
    with open("data/fake_reply.json", "r", encoding="utf-8") as file:
        reply = json.load(file)

note = reply["choices"][0]["message"]["content"]

Path("ai/note_draft.txt").write_text(note, encoding="utf-8")

print("AI prompt saved to ai/prompt.txt")
print("AI note saved to ai/note_draft.txt")
print("Mode:", mode)
