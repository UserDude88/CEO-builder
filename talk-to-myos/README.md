# Talk to MyOS

Hit the Action Button. Speak. MyOS picks the right thinking mode and runs it.

No decisions required from you.

---

## What This Is

A voice-first pipeline that connects your iPhone Action Button to a Claude-powered OS that knows you.

**Pipeline:**
1. iPhone Action Button → iOS Shortcut captures voice (Wispr Flow or native dictation)
2. Shortcut POSTs transcript to this server running on your Mac
3. **Dispatcher** (Claude Haiku): reads transcript, picks one of six modes
4. **Executor** (Claude Sonnet): loads the mode + your context, runs the conversation
5. Response returns to your phone
6. Every interaction logs to your Obsidian vault (`Brain/talk-to-os-log.md`)

---

## Six Modes

| Mode | When It Runs |
|------|-------------|
| `mirror-mode` | Stuck, circling, brain dump. Default. |
| `sparring-mode` | Testing a position, plan, or belief. |
| `scout-mode` | Looking for what you already wrote or know. |
| `translator-mode` | Anything involving Jason or Project Graph tech. |
| `prep-mode` | Something coming up — pitch, meeting, call. |
| `build-mode` | A decision exists and you need the artifact made. |

Build is not the default. Build only runs after thinking.

---

## Setup (Weekend Build)

### 1. Install dependencies

```bash
cd talk-to-myos
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env: add your ANTHROPIC_API_KEY and OBSIDIAN_VAULT_PATH
```

Get an Anthropic API key at `console.anthropic.com`.

### 3. Test the pipeline from terminal

```bash
source .venv/bin/activate
export $(cat .env | xargs)
python main.py "I keep going back to MyOS instead of Project Graph and I don't know why"
```

You should see a mode picked and a response. Check your Obsidian vault for the log entry.

### 4. Start the server

```bash
export $(cat .env | xargs)
uvicorn api_server:app --host 0.0.0.0 --port 8000
```

### 5. Set up the iOS Shortcut

See `ios-shortcut-setup.md` for step-by-step instructions.

---

## File Structure

```
talk-to-myos/
├── modes/
│   ├── mirror-mode.md       ← How each mode works (the actual prompts)
│   ├── sparring-mode.md
│   ├── scout-mode.md
│   ├── translator-mode.md
│   ├── prep-mode.md
│   └── build-mode.md
├── dispatcher.py            ← Haiku call: transcript → mode name
├── executor.py              ← Sonnet call: transcript + mode → response
├── logger.py                ← Appends to Obsidian vault
├── main.py                  ← CLI entry point (test from terminal)
├── api_server.py            ← FastAPI server for iOS Shortcut
├── requirements.txt
├── .env.example
└── ios-shortcut-setup.md   ← Step-by-step iOS Shortcut instructions
```

---

## Phase 2 (After This Works for a Week)

Add read access to a slice of your Obsidian vault — `today.md` and active project notes. Scout mode becomes much more useful. Translator mode can pull actual notes from Project Graph conversations.

Don't add this until Phase 1 runs reliably for a week.

---

## Logging

Every interaction appends to `$OBSIDIAN_VAULT_PATH/Brain/talk-to-os-log.md`:

```markdown
## 2026-05-03 09:14 — mirror-mode

**Scott:** I keep going back to MyOS stuff instead of Project Graph...

**OS (mirror-mode):** Running mirror mode. Here's what I heard: ...
```

This log is how you'll know which modes are actually useful and which the dispatcher is getting wrong.
