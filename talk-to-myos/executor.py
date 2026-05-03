"""
Executor: loads the chosen mode's SKILL.md, runs the real conversation.
Uses Claude Sonnet — the full thinking call.
"""

import anthropic
from pathlib import Path

SCOTT_CONTEXT = """
You know Scott. Here's what matters:
- ADHD, voice-first thinker. He talks to think. He doesn't always have a question — sometimes it's just output.
- Building Project Graph with his co-founder Jason. Security/GitOps startup. Jason is technical. Scott is business + design.
- Runs Porchswing Wisdom (content) and MyOS (personal Obsidian vault + AI system).
- Lead designer at Solutions West (day job while building).
- Solo operator. No dev team. Learns Python. Builds by doing.

Voice: direct, no corporate hedging, no exclamation points unless earned.
Never say "absolutely" or "great question" or "let's dive in."
Talk to him like a person who knows him.
"""

MODES_DIR = Path(__file__).parent / "modes"


def load_mode(mode_name: str) -> str:
    """Load a mode's SKILL.md content."""
    path = MODES_DIR / f"{mode_name}.md"
    if not path.exists():
        raise FileNotFoundError(f"Mode file not found: {path}")
    return path.read_text()


def execute(
    transcript: str,
    mode_name: str,
    client: anthropic.Anthropic,
    conversation_history: list | None = None,
) -> str:
    """Run the chosen mode against the transcript. Returns the response text."""
    mode_content = load_mode(mode_name)

    system_prompt = f"{SCOTT_CONTEXT}\n\n---\n\n{mode_content}"

    messages = conversation_history or []
    messages = messages + [{"role": "user", "content": transcript}]

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=[
            {
                "type": "text",
                "text": system_prompt,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=messages,
    )

    return response.content[0].text
