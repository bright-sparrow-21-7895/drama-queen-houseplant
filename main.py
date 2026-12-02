"""Write a dramatic one-line complaint from an unwatered houseplant.

The program writes the plant's single line of dialogue to
/output/entry.txt as UTF-8 text with no trailing newline, so the
entry is exactly one line of 1-140 characters.
"""

from pathlib import Path

ENTRY = "Seven days without water and you call this a home? I photosynthesize spite now \u2014 my leaves are filing a formal complaint."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the line exactly as written.
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
