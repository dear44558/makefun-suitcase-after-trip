"""Write the entry to /output/entry.txt.

Standard library only. Set MAKEFUN_OUTPUT_DIR to redirect the output
directory for local testing; the grader uses /output.
"""
import os
from pathlib import Path

LINE = 'You packed three outfits for a two-day trip, dragged me over cobblestones, then left me by the door for a week. Unzip me or adopt me.'
CAP = 160


def main() -> None:
    if not 1 <= len(LINE) <= CAP:
        raise ValueError(f"entry must be 1..{CAP} characters, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
