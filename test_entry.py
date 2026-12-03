"""Check /output/entry.txt (fallback ./output/entry.txt) against the gate."""

import os


def read_entry() -> str:
    for path in ("/output/entry.txt", "./output/entry.txt"):
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                return f.read()
    raise FileNotFoundError("entry.txt not found in /output or ./output")


def main() -> None:
    text = read_entry()
    assert text.strip(), "entry is empty"
    assert 1 <= len(text) <= 199, f"length {len(text)} out of range 1-199"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    print(f"PASS {len(text)} chars: {text}")


if __name__ == "__main__":
    main()
