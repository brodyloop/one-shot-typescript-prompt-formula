#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula entry to /output/entry.txt.

The entry is a reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in one shot.
"""

import os

ENTRY_TEXT = (
    "You are a senior TypeScript engineer. Build <APP> with strict TS "
    "(no any, no unknown casts, no @ts-ignore), zod-validated inputs, "
    "explicit Result<T,E> error handling, no silent catch. Write Vitest "
    "tests for every public function first, then the code. Run tsc "
    "--noEmit, eslint, and tests; fix until all green. Show: file tree, "
    "test output, and a 3-line proof that each requirement is met before "
    "calling it shipped. No new deps without asking."
)


def main() -> None:
    # Gate: the entry must be 1-1000 chars of non-whitespace UTF-8 text.
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1-1000 chars")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
