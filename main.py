"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner (<=140 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (default: output/).
"""

import os

LINE = (
    "I fact-check my AI assistant with a second one, "
    "then side with whichever agrees with me."
)


def main() -> None:
    text = LINE.strip()
    # Gate asserts: UTF-8 text, 1-140 chars, not only white space, one line.
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.isascii(), "ASCII only: smaller bytes win an exact tie"
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
