#!/usr/bin/env sh
# chat.sh: one chat request with curl
curl https://api.tokenomixai.com/v1/chat/completions \
  -H "Authorization: Bearer $TOKENOMIXAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"model\": \"$TOKENOMIXAI_MODEL\", \"messages\": [{\"role\": \"user\", \"content\": \"Explain an API in one sentence.\"}]}"
