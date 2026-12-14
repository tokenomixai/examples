# bot.py
import os
from collections import defaultdict, deque

from openai import AsyncOpenAI
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

client = AsyncOpenAI(
    base_url="https://api.tokenomixai.com/v1",
    api_key=os.environ["TOKENOMIXAI_API_KEY"],
)
MODEL = os.environ["TOKENOMIXAI_MODEL"]
SYSTEM = "You are our shop assistant. Answer briefly and politely."

# last 10 messages per chat: every request resends the history, so keep it short
history = defaultdict(lambda: deque(maxlen=10))


async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat = history[update.effective_chat.id]
    chat.append({"role": "user", "content": update.message.text})
    res = await client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": SYSTEM}, *chat],
    )
    answer = res.choices[0].message.content or "(empty)"
    chat.append({"role": "assistant", "content": answer})
    await update.message.reply_text(answer)


app = ApplicationBuilder().token(os.environ["TELEGRAM_BOT_TOKEN"]).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
