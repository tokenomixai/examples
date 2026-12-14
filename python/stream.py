# stream.py
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.tokenomixai.com/v1", api_key=os.environ["TOKENOMIXAI_API_KEY"])

stream = client.chat.completions.create(
    model=os.environ["TOKENOMIXAI_MODEL"],
    messages=[{"role": "user", "content": "Write three name ideas for a coffee shop."}],
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
