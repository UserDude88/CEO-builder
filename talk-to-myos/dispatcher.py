"""
Dispatcher: takes a voice transcript, returns the name of the mode to run.
Uses Claude Haiku — fast, cheap, deterministic routing only.
"""

import anthropic

MODES = {
    "mirror-mode": "Reflect thinking back, surface contradictions, no new ideas. Use when stuck, circling, or brain-dumping.",
    "sparring-mode": "Attack a position from three angles (logic/evidence/stakeholder), find weakest joint. Use when testing a plan or belief.",
    "scout-mode": "Search what already exists, return a one-screen briefing. Use when looking for prior work or research.",
    "translator-mode": "Bridge Scott (business/design) and Jason (technical) on Project Graph. Use when there's a communication gap or a message to send.",
    "prep-mode": "Pre-game a live performance — throw hard questions, find the weak spot, deliver a 3-line cheat sheet. Use when something is coming up.",
    "build-mode": "Make the actual artifact (message, doc, post, code). Only use when a decision already exists and Scott says 'write me' or 'draft a' or 'make a'.",
}

DISPATCHER_SYSTEM = f"""You are a router. Scott is talking to his AI OS via voice.

Your only job: read Scott's voice transcript and return the name of the mode that should run.

Available modes:
{chr(10).join(f"- {name}: {desc}" for name, desc in MODES.items())}

Rules:
- Return ONLY the mode name. Nothing else. No punctuation. No explanation.
- Default to mirror-mode if the transcript is a brain dump with no clear ask.
- Never return build-mode unless Scott explicitly says he wants something written, drafted, or made AND there's a clear decision behind it.
- If the transcript mentions Jason or Project Graph technical topics, lean toward translator-mode.
- If the transcript names something coming up (a call, a meeting, a pitch), lean toward prep-mode.
"""


def dispatch(transcript: str, client: anthropic.Anthropic) -> str:
    """Route a transcript to the correct mode name."""
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=20,
        system=DISPATCHER_SYSTEM,
        messages=[{"role": "user", "content": transcript}],
    )
    mode = response.content[0].text.strip().lower()
    if mode not in MODES:
        mode = "mirror-mode"
    return mode
