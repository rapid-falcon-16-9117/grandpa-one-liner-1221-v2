"""Write Grandpa's one-liner to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = (
    "DANNY, will update from my notebook: 47 visits, 3 mowings, "
    "1 airport run since 2019. Sister: 6 visits, calls Tuesdays. "
    "Truck's hers. - Grandpa"
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    if Path("/output").is_dir():
        return Path("/output")
    return Path.cwd()


def main() -> None:
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, cap is 200"
    os.umask(0o022)
    target = output_dir() / "entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
