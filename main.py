import os
from pathlib import Path

LINE = (
    'Restart required: 40 idle minutes weren\'t enough — '
    "I waited 30 seconds into your screen-share. "
    "Timing is a feature."
)


def main() -> None:
    """Write the one-line popup to entry.txt in the harness output dir."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
