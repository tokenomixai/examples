# TokenomixAI examples

Small, runnable examples for the TokenomixAI API. The API is OpenAI-compatible:
any OpenAI SDK works with the base URL `https://api.tokenomixai.com/v1` and your `sk-tkx-...` key.

| Folder | What it does | Guide |
|---|---|---|
| [`python/`](python) | One request and a streaming request with the `openai` SDK | [Python](https://tokenomixai.com/en/guides/python) |
| [`curl/`](curl) | One chat request and a remaining-quota check | [Docs](https://tokenomixai.com/en/docs) |
| [`telegram-bot/`](telegram-bot) | Telegram chatbot with short per-chat memory | [Chatbot](https://tokenomixai.com/en/guides/chatbot) |
| [`whatsapp-cloud-api/`](whatsapp-cloud-api) | WhatsApp chatbot on the official Cloud API (webhook, signature check) | [WhatsApp](https://tokenomixai.com/en/guides/whatsapp) |
| [`whatsapp-baileys/`](whatsapp-baileys) | WhatsApp chatbot through Baileys (WhatsApp Web, scan a QR code). Unofficial: the number can be banned | [Baileys](https://tokenomixai.com/en/guides/whatsapp-baileys) |
| [`n8n/`](n8n) | HTTP Request node settings for n8n | [n8n](https://tokenomixai.com/en/guides/n8n) |

## Setup

Every example reads two environment variables:

```bash
export TOKENOMIXAI_API_KEY="sk-tkx-..."
export TOKENOMIXAI_MODEL="model-id"
```

Windows PowerShell: `$env:TOKENOMIXAI_API_KEY="sk-tkx-..."`.

- Key: [console.tokenomixai.com](https://console.tokenomixai.com) after you buy a package at [tokenomixai.com](https://tokenomixai.com/en/).
- Model ID: pick one from the live list at [tokenomixai.com/en/model](https://tokenomixai.com/en/model/), or `GET /v1/models` with your key.

Never put the key in code or commit it. The bots need extra secrets (Telegram bot token, Meta tokens); each file lists them at the top.

## Run

```bash
# Python
pip install -r python/requirements.txt
python python/chat.py

# curl
sh curl/chat.sh
sh curl/quota.sh

# Telegram bot (also needs TELEGRAM_BOT_TOKEN)
pip install -r telegram-bot/requirements.txt
python telegram-bot/bot.py

# WhatsApp Baileys (Node.js 20+)
cd whatsapp-baileys && npm install && npm start
```

The step-by-step guides (setup, Meta webhook, tips against bans) are at [tokenomixai.com/en/guides](https://tokenomixai.com/en/guides).

## Bahasa Indonesia

Contoh kecil yang bisa langsung dijalankan untuk API TokenomixAI. Isi dua variabel lingkungan di atas
(`TOKENOMIXAI_API_KEY` dan `TOKENOMIXAI_MODEL`), lalu jalankan file di folder yang kamu perlu.
Panduan lengkap: [tokenomixai.com/panduan](https://tokenomixai.com/panduan).

## License

MIT
