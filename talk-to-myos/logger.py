"""
Logger: appends each interaction to a markdown file in the Obsidian vault.
One file, chronological, easy to search.
"""

import os
from datetime import datetime
from pathlib import Path


def get_log_path() -> Path:
    vault_path = os.environ.get("OBSIDIAN_VAULT_PATH", "")
    if vault_path:
        log_path = Path(vault_path) / "Brain" / "talk-to-os-log.md"
    else:
        log_path = Path.home() / "talk-to-os-log.md"
    return log_path


def append_interaction(transcript: str, mode: str, response: str) -> Path:
    """Append one interaction to the log file. Returns the path written to."""
    log_path = get_log_path()
    log_path.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    entry = f"""
---

## {timestamp} — {mode}

**Scott:** {transcript.strip()}

**OS ({mode}):** {response.strip()}

"""

    if not log_path.exists():
        log_path.write_text(
            "# Talk to OS Log\n\nEvery interaction with MyOS, in order.\n"
        )

    with open(log_path, "a") as f:
        f.write(entry)

    return log_path
