"""Copy the bundled image to the requested output directory deterministically, with no network access or randomness.

The image is a photo-led newspaper front page summing up Sunday 6 December 2026 in 53 dated, sourced stories.
"""

import os
from pathlib import Path
import shutil

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
output_file = output_dir / "entry.png"
shutil.copyfile(Path(__file__).resolve().parent / "entry.png", output_file)
try:
    output_file.chmod(0o644)
except OSError:
    pass
