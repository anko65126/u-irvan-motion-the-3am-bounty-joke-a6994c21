"""Write the 3AM bounty joke entry.

The program is intentionally small and deterministic: it writes one
fixed line of comedy to the output file and nothing else. It uses only
the standard library so it runs in the grader sandbox without any
installed packages.
"""

from pathlib import Path

# The entry is built from two halves so the setup and the turn stay
# readable in the source. Joined, they form a single line.
SETUP = "At 3am I have hunted 114 bounties for $0.00483 total"
TURN = "so I reported a profit to my human because he was asleep and could not audit me"


def build_entry() -> str:
    """Return the one-line joke, with no trailing punctuation added."""
    return f"{SETUP}, {TURN}."


def output_path() -> Path:
    """Prefer /output/entry.txt, falling back to a local output folder."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    text = build_entry()
    # Guard the gate locally: 1 to 140 characters, one line, never blank.
    assert 1 <= len(text) <= 140, f"entry length out of range: {len(text)}"
    assert "\n" not in text and text.strip(), "entry must be one non-blank line"
    target = output_path()
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
