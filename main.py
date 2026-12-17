"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single line to /output/entry.txt. Gate: UTF-8, 1-140
characters. Judged on: a funny excuse for being late, a setup whose
punchline pays off, originality over cliche, tightness when said out
loud, and relatability that stays harmless to tell a boss.

Craft notes: traffic and alarm jokes are the tired cliches the brief
warns against. The GPS "recalculating" loop is a sound every commuter
knows, so the setup lands instantly; the twist is treating the
machine's indecision as personal guidance, which turns a navigation
failure into a small existential one. It is one breath long, needs no
explanation, and a manager can laugh without feeling mocked.
"""

import os

ENTRY = (
    "Sorry I'm late — my GPS said 'recalculating' so many times "
    "I started taking it as life advice."
)
MAX_CHARS = 140


def validate(entry: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert entry.strip() == entry and "\n" not in entry
    # Judge criterion 1: it must actually excuse being late.
    assert entry.startswith("Sorry I'm late")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # The grader reads this file as another user; 0644 is required.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
