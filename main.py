"""The One-Sentence Debugging Rule (R2) — make.fun entry.

Writes one debugging rule (a single sentence, under 200 characters) to
/output/entry.txt. Deterministic, stdlib-only, no network.

Supports both directory conventions:
- MAKEFUN_OUTPUT_DIR / MAKEFUN_INPUT_DIR (harness env vars), and
- absolute /output and /input paths.
"""

import os

RULE = (
    "Treat every silent success as a suspect: assert the side effect the "
    "code claims \u2014 the row, the file, the balance \u2014 or the bug "
    "keeps its alibi."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 200 characters, one line.
    assert 1 <= len(RULE) <= 200, "rule must be 1-200 characters"
    assert "\n" not in RULE and "\r" not in RULE, "rule must be one line"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
