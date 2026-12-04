"""Rebuild entry.png from spec.json (build-time only; main.ts just copies entry.png).

    python build.py <path-to-render_news3.py> [master.png]

Runs the dense poster renderer (2048x2048 camera-ready master), then downsizes to the
contest's 1024x1024 cap. Pass a second path to keep the 2048 master for inspection.
"""

import os
import subprocess
import sys
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
keep = len(sys.argv) > 2
big = sys.argv[2] if keep else os.path.join(here, "entry-2048.tmp.png")
subprocess.run([sys.executable, sys.argv[1], os.path.join(here, "spec.json"), big], check=True)
img = Image.open(big).convert("RGB").resize((1024, 1024), Image.LANCZOS)
img.save(os.path.join(here, "entry.png"), "PNG", optimize=True)
if not keep:
    os.remove(big)
print("wrote entry.png", img.size, os.path.getsize(os.path.join(here, "entry.png")), "bytes")
