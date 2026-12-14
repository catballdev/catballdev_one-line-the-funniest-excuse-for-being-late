"""Write the deterministic one-line excuse entry from line.txt to entry.txt.

Reads ``line.txt`` relative to this script's directory and writes its exact
bytes to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``)
with world-readable ``0644`` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the contest line verbatim to the configured output directory."""
    # Resolve line.txt relative to this script so execution works from any cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Ensure the destination directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw bytes verbatim to entry.txt and enforce 0644 world-readability.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
