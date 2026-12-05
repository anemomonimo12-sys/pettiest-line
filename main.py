"""pettiest-line: a tiny program that records one petty act by a printer.

A printer that waits until page 47 of 48 to run out of ink, then prints the
last page in pale gray, is doing the pettiest thing a piece of software can
do to a person. This program writes that one line to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

MIN_LINE_LENGTH = 1
MAX_LINE_LENGTH = 140


def build_line() -> str:
    """Compose the entry line from its named parts."""
    printer_waited = "My printer waited until page 47 of 48 to run out of ink"
    last_page = "then printed the last page in pale gray"
    tone = "like it was doing me a favor"
    return f"{printer_waited}, {last_page}, {tone}."


def validate_line(line: str) -> None:
    """Make sure the entry is exactly one line within the length limits."""
    if len(line) < MIN_LINE_LENGTH:
        raise ValueError(
            f"entry line must be at least {MIN_LINE_LENGTH} character long"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line, not several")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters, "
            f"over the {MAX_LINE_LENGTH}-character limit"
        )


def write_entry(path: Path, line: str) -> None:
    """Create the output directory and write the line with a trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    line = build_line()
    validate_line(line)
    write_entry(OUTPUT_PATH, line)


if __name__ == "__main__":
    main()
