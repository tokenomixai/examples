#!/usr/bin/env sh
# quota.sh: remaining quota, answered by the gateway itself (uses no quota)
curl https://api.tokenomixai.com/v1/quota \
  -H "Authorization: Bearer $TOKENOMIXAI_API_KEY"
