import os
from pathlib import Path

ENTRY = "Your drool glued your cheek to my case, you missed standup, and I'm the one who trapped you?"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(ENTRY.encode("utf-8"))
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
