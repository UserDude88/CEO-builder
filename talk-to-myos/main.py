"""
main.py — the full pipeline.

Transcript in → dispatch (Haiku picks mode) → execute (Sonnet runs it) → log → response out.

Usage:
  python main.py "I keep going back to MyOS stuff instead of Project Graph and I don't know why"
  python main.py  (prompts for input if no argument)
"""

import sys
import os
import anthropic
from dispatcher import dispatch
from executor import execute
from logger import append_interaction


def run(transcript: str) -> dict:
    """Run the full pipeline. Returns {mode, response, log_path}."""
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    mode = dispatch(transcript, client)
    print(f"[{mode}]", flush=True)

    response = execute(transcript, mode, client)

    log_path = append_interaction(transcript, mode, response)

    return {"mode": mode, "response": response, "log_path": str(log_path)}


def main():
    if len(sys.argv) > 1:
        transcript = " ".join(sys.argv[1:])
    else:
        print("What's on your mind? ", end="", flush=True)
        transcript = input().strip()

    if not transcript:
        print("Nothing to process.")
        return

    result = run(transcript)
    print(f"\n{result['response']}")
    print(f"\n(logged to {result['log_path']})")


if __name__ == "__main__":
    main()
