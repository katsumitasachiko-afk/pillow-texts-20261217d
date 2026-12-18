"""Generate the single pillow-text entry for the competition."""

import os
from pathlib import Path


ENTRY = "You scrolled 312 minutes after midnight, so my landlord served notice; I’m moving under the dresser, where your thumbs can’t reach me.\n"


def validate_entry(text: str) -> None:
    """Raise a clear assertion error if the submission violates its gate."""
    assert 105 <= len(text) <= 137, "entry must contain 105-137 characters"
    assert 16 <= len(text.split()) <= 26, "entry must contain 16-26 words"
    assert text.endswith(".\n"), "entry must end with a period and newline"
    assert text.count("\n") == 1, "entry must be exactly one line"
    assert "\n" not in text[:-1], "entry must not contain an interior line break"


def main() -> None:
    """Validate the entry and write it as UTF-8 in the selected output directory."""
    validate_entry(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
