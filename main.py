"""Copy the bundled image deterministically, without network access or randomness.

The photo-led newspaper front page sums up Sunday 6 December 2026 in 53 dated, sourced stories.
"""

import os
from pathlib import Path
import shutil


def install_image():
    """Place the bundled entry image in the selected output directory."""
    source_path = Path(__file__).resolve().with_name("entry.png")
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    output_path = output_directory / "entry.png"

    shutil.copyfile(source_path, output_path)
    try:
        output_path.chmod(0o644)
    except OSError:
        pass

    if output_path.stat().st_size != source_path.stat().st_size:
        raise OSError("Copied image size does not match the bundled image")


if __name__ == "__main__":
    install_image()
