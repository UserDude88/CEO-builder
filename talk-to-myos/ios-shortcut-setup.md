# iOS Shortcut Setup — Talk to MyOS

Action Button → speak → MyOS responds.

---

## What You're Building

iPhone Action Button triggers a Shortcut that:
1. Captures your voice (via Wispr Flow or native dictation)
2. POSTs the transcript to the server running on your Mac
3. Gets back a response
4. Displays it (and optionally reads it aloud)

---

## Step 1: Get Your Mac's Local IP

On your Mac:
```
Settings → Wi-Fi → click the (i) next to your network → IP Address
```
Write it down. Example: `192.168.1.42`

Your iPhone and Mac need to be on the same Wi-Fi.

---

## Step 2: Start the Server on Your Mac

In a terminal:
```bash
cd /path/to/CEO-builder/talk-to-myos
source .venv/bin/activate  # or however you manage your Python env
uvicorn api_server:app --host 0.0.0.0 --port 8000
```

You should see: `Uvicorn running on http://0.0.0.0:8000`

Test it: open `http://<your-mac-ip>:8000/health` in Safari on your iPhone. Should return `{"status":"ok"}`.

---

## Step 3: Build the Shortcut

Open **Shortcuts** app on iPhone. Tap **+** to create a new shortcut.

Add these actions in order:

### If using Wispr Flow:
Wispr Flow runs in the background and auto-pastes transcripts. The cleanest flow:

1. **Action: "Get Clipboard"** — grabs whatever Wispr Flow just transcribed
2. **Action: "Get Contents of URL"**
   - URL: `http://<your-mac-ip>:8000/talk`
   - Method: POST
   - Request Body: JSON
   - JSON fields: `transcript` → **Clipboard**
3. **Action: "Get Dictionary Value"**
   - Dictionary: **Contents of URL**
   - Key: `response`
4. **Action: "Show Result"** (or "Speak Text" for audio back)
   - Text: **Dictionary Value**

### If using native iOS Dictation instead:

1. **Action: "Dictate Text"** — records your voice, returns transcript
2. **Action: "Get Contents of URL"**
   - URL: `http://<your-mac-ip>:8000/talk`
   - Method: POST
   - Request Body: JSON
   - JSON fields: `transcript` → **Dictated Text**
3. **Action: "Get Dictionary Value"**
   - Key: `response`
4. **Action: "Show Result"** or **"Speak Text"**

---

## Step 4: Assign to Action Button

**Settings → Action Button → Shortcut → [your shortcut name]**

---

## Step 5: Optional — See the Mode

Add a second "Show Result" action before the main one:
- **Action: "Get Dictionary Value"** with Key: `mode`
- **Action: "Show Notification"** with: **Dictionary Value**

This shows you which mode ran — useful during the first few weeks while you're calibrating.

---

## Troubleshooting

**"Connection refused"**: Mac server isn't running. Check terminal.

**"Cannot connect to host"**: iPhone and Mac on different networks. Check Wi-Fi.

**"API key not set"**: Make sure `.env` is loaded before starting uvicorn. Run `export $(cat .env | xargs) && uvicorn api_server:app --host 0.0.0.0 --port 8000`

**Wispr Flow not in clipboard**: Wispr Flow may paste directly into the focused field rather than clipboard. If that's the case, use the "Dictate Text" approach instead — it's more reliable with Shortcuts.

---

## Phase 2: Make It Work From Anywhere (Not Just Home Wi-Fi)

When local Wi-Fi isn't enough, use **Tailscale** (free, 5 minutes to set up):
1. Install Tailscale on Mac and iPhone
2. Both get permanent IPs on a private network
3. Replace `192.168.1.42` with your Mac's Tailscale IP in the Shortcut
4. Works anywhere — office, coffee shop, on the road

This is the fastest path to "it always works."
