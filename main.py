"""Write one line: the funniest excuse for being late to work (140 chars max)."""
import os

ENTRY = "Sorry I'm late — my GPS said 'recalculating' so many times I started taking it as life advice."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert '\n' not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
