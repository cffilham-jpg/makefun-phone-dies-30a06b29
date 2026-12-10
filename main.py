"""Write the contest entry as exact UTF-8 bytes."""

import os
from pathlib import Path
import tempfile


ENTRY = "At 1%, the charger was plugged into itself."


def write_entry() -> Path:
    if not ENTRY.strip() or len(ENTRY) > 140:
        raise ValueError("The entry must contain 1 to 140 characters of non-blank text.")

    payload = ENTRY.encode("utf-8")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        destination = Path(configured)
        destination.mkdir(parents=True, exist_ok=True)
        output = destination / "entry.txt"
        output.write_bytes(payload)
        return output

    for destination in (Path("/output"), Path("./out")):
        try:
            destination.mkdir(parents=True, exist_ok=True)
            output = destination / "entry.txt"
            output.write_bytes(payload)
            return output
        except OSError:
            continue

    output = Path(tempfile.mkdtemp()) / "entry.txt"
    output.write_bytes(payload)
    return output


if __name__ == "__main__":
    print(write_entry())
