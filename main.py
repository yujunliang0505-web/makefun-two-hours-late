"""Two Hours Late, One Perfect Excuse - make.fun entry.

Writes one text message to the boss (at most 25 words, within the
180-character gate) to /output/entry.txt, falling back to ./output/
when /output is not writable.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
CANDIDATES = (Path("/output"), ROOT / "output")
MAX_CHARS = 180
MAX_WORDS = 25

LINE = (
    "Boss, my alarm clock unionized overnight and negotiated a "
    "two-hour snooze; I'm awake now and sprinting in."
)


def emit(text: str, directories) -> Path:
    """Write text into the first writable directory; return the path."""
    last_error = None
    for directory in directories:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError as error:
            last_error = error
    raise RuntimeError(f"no writable output directory: {last_error}")


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} characters, outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if len(LINE.split()) > MAX_WORDS:
        print(f"line is {len(LINE.split())} words, over {MAX_WORDS}", file=sys.stderr)
        return 1
    # One text message only: the excuse itself, nothing after it but a newline.
    written = emit(LINE, CANDIDATES)
    print(f"wrote {written}: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
