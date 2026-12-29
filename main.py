"""make.fun entry: one-line recipe for the perfect grilled cheese sandwich.

Standard library only. Running this script writes the chosen sentence
(single line, UTF-8, 1-180 characters) to /output/entry.txt.
"""

from pathlib import Path

# The core of a perfect grilled cheese: buttered bread outside, cheese inside,
# medium-low heat so the bread browns at the same pace the cheese melts,
# one flip, and stop as soon as both sides are golden and the cheese gives.
SENTENCE = (
    "Butter the outside of two slices of bread, lay cheese between them, then cook "
    "over medium-low heat, flipping once, until both sides are golden and the cheese melts."
)

OUT = Path("/output/entry.txt")
MIN_CHARS, MAX_CHARS = 1, 180


def validate(text: str) -> None:
    # self-checks: the entry must be one plain English line, 1-180 chars, UTF-8
    assert isinstance(text, str), "not text"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, f"length {len(text)} out of range"
    assert "\\n" not in text and "\\r" not in text, "must be a single line"
    assert text == text.strip(), "stray leading/trailing whitespace"
    assert text.isascii(), "expected plain English"
    assert len(text.encode("utf-8")) == len(text), "byte length drifted from char count"


def main() -> None:
    validate(SENTENCE)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(SENTENCE, encoding="utf-8")
    # read back and confirm the file on disk matches the validated sentence
    assert OUT.read_text(encoding="utf-8") == SENTENCE, "file content mismatch"
    print(SENTENCE)
    print(f"[self-check ok] {len(SENTENCE)} chars, single line, UTF-8 -> {OUT}")


if __name__ == "__main__":
    main()
