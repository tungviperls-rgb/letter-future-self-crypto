"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text of 1 to 500 characters, never only white space.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "On March 14, 2024, I clicked approve on a coin I found at 2 a.m., "
    "and $412 drained from my wallet in eleven minutes. "
    "I told myself it was research. It was impatience wearing a nicer name.\n"
    "\n"
    "Next time a chart feels like a door, remember this: "
    "if you cannot explain what you are buying in one sentence, "
    "do not buy it.\n"
    "\n"
    "Keep the door closed.\n"
    "\n"
    "Love, past me"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    os.chmod(path, 0o644)
    print(LETTER)


if __name__ == "__main__":
    main()
