// wa-bot.mjs
import makeWASocket, { DisconnectReason, isJidBroadcast, isJidGroup, isJidNewsletter, isJidStatusBroadcast, useMultiFileAuthState } from 'baileys'
import OpenAI from 'openai'
import qrcode from 'qrcode-terminal'

const client = new OpenAI({ baseURL: 'https://api.tokenomixai.com/v1', apiKey: process.env.TOKENOMIXAI_API_KEY })
const MODEL = process.env.TOKENOMIXAI_MODEL
const SYSTEM = 'You are our shop assistant on WhatsApp. Answer briefly and politely.'

const history = new Map() // last 10 messages per chat
const lastReply = new Map() // time of the last reply per chat
const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

async function answer(jid, text) {
  const chat = history.get(jid) ?? []
  chat.push({ role: 'user', content: text })
  const res = await client.chat.completions.create({
    model: MODEL,
    messages: [{ role: 'system', content: SYSTEM }, ...chat],
  })
  const out = res.choices[0].message.content || '(empty)'
  chat.push({ role: 'assistant', content: out })
  history.set(jid, chat.slice(-10))
  return out
}

async function start() {
  // the auth folder = full access to the WhatsApp account: never share or commit it
  const { state, saveCreds } = await useMultiFileAuthState('auth')
  const sock = makeWASocket({ auth: state })
  sock.ev.on('creds.update', saveCreds)
  sock.ev.on('connection.update', ({ connection, lastDisconnect, qr }) => {
    if (qr) qrcode.generate(qr, { small: true })
    if (connection === 'close' && lastDisconnect?.error?.output?.statusCode !== DisconnectReason.loggedOut) start()
  })
  sock.ev.on('messages.upsert', async ({ messages, type }) => {
    if (type !== 'notify') return
    for (const m of messages) {
      const jid = m.key.remoteJid
      const text = m.message?.conversation || m.message?.extendedTextMessage?.text
      // incoming private chats only: not your own messages, groups, status, broadcasts, channels
      if (m.key.fromMe || !text || isJidGroup(jid) || isJidStatusBroadcast(jid) || isJidBroadcast(jid) || isJidNewsletter(jid)) continue
      if (Date.now() - (lastReply.get(jid) ?? 0) < 5000) continue // at most 1 reply per 5 seconds per chat
      lastReply.set(jid, Date.now())
      await sock.readMessages([m.key])
      await sock.sendPresenceUpdate('composing', jid)
      const out = await answer(jid, text)
      await sleep(1500 + Math.min(out.length * 30, 6000)) // pause like a person typing
      await sock.sendMessage(jid, { text: out })
    }
  })
}

start()
