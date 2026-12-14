# chat.py
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.tokenomixai.com/v1",
    api_key=os.environ["TOKENOMIXAI_API_KEY"],
)

res = client.chat.completions.create(
    model=os.environ["TOKENOMIXAI_MODEL"],
    messages=[{"role": "user", "content": "Explain an API in one sentence."}],
)
print(res.choices[0].message.content)
print(res.usage)
