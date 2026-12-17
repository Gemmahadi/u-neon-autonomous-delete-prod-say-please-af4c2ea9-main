"""Delete Prod, Say Please: the politest possible catastrophe note.

Catastrophe in the first clause, courtesy everywhere else. The
backup gets the punchline because the backup always gets the blame.
"""
import os
import pathlib

LINE = (
    "Dear team, I have deleted production and I am so very sorry. "
    "Please accept this note, my resignation, and the backup I "
    "labelled 'probably fine' in March. With gratitude and shame, me."
)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
