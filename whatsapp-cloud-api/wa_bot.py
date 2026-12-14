# wa_bot.py
import hashlib
import hmac
import os
from collections import defaultdict, deque

import requests
from flask import Flask, abort, request
from openai import OpenAI

client = OpenAI(
    base_url="https://api.tokenomixai.com/v1",
    api_key=os.environ["TOKENOMIXAI_API_KEY"],
)
MODEL = os.environ["TOKENOMIXAI_MODEL"]
SYSTEM = "You are our shop assistant on WhatsApp. Answer briefly and politely."

GRAPH = "https://graph.facebook.com/v23.0"
WA_TOKEN = os.environ["WA_TOKEN"]
PHONE_ID = os.environ["WA_PHONE_NUMBER_ID"]
APP_SECRET = os.environ["WA_APP_SECRET"].encode()
VERIFY_TOKEN = os.environ["WA_VERIFY_TOKEN"]

# last 10 messages per number: every request resends the history, so keep it short
history = defaultdict(lambda: deque(maxlen=10))
seen = set()  # message IDs already answered: Meta can deliver the same webhook more than once
app = Flask(__name__)


@app.get("/webhook")
def verify():
    # called once by Meta when you register the Callback URL
    if request.args.get("hub.mode") == "subscribe" and request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge", "")
    abort(403)


@app.post("/webhook")
def incoming():
    # reject requests not sent by Meta (HMAC signature with the App Secret)
    sig = request.headers.get("X-Hub-Signature-256", "")
    good = "sha256=" + hmac.new(APP_SECRET, request.get_data(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, good):
        abort(403)
    for entry in request.get_json().get("entry", []):
        for change in entry.get("changes", []):
            for msg in change.get("value", {}).get("messages", []):
                if msg.get("type") == "text" and msg["id"] not in seen:
                    seen.add(msg["id"])
                    reply(msg["from"], msg["text"]["body"])
    return "ok"


def reply(to: str, text: str) -> None:
    chat = history[to]
    chat.append({"role": "user", "content": text})
    res = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": SYSTEM}, *chat],
    )
    answer = res.choices[0].message.content or "(empty)"
    chat.append({"role": "assistant", "content": answer})
    requests.post(
        f"{GRAPH}/{PHONE_ID}/messages",
        headers={"Authorization": f"Bearer {WA_TOKEN}"},
        json={"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": answer}},
        timeout=30,
    ).raise_for_status()


if __name__ == "__main__":
    app.run(port=8000)
