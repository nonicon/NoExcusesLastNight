"""No Excuses, Said Last Night.

Writes a single line of text from an alarm clock after the fifth snooze
to entry.txt in the output directory. Standard library only.
"""

import os

# The clock's one line holds the owner to last night's promise
# while the duvet wins and the 9 a.m. takes notes.
LINE = (
    "Fifth snooze. You told me 'no excuses' last night, out loud, "
    "like I was the problem. The duvet's winning; your 9 a.m. is taking notes."
)


def main() -> None:
    """Write the single-line entry to the output directory."""
    assert 1 <= len(LINE) <= 139, "entry must be 1 to 139 characters"
    assert "\n" not in LINE, "entry must be one line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
