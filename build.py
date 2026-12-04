"""Rebuild entry.png from spec.json (build-time only; main.ts just copies entry.png).

    python build.py <path-to-render_news2.py>

Runs the poster renderer (1536x1536), then downsizes to the contest's 1024x1024 cap.
"""

import os
import subprocess
import sys
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
big = os.path.join(here, "entry-1536.tmp.png")
subprocess.run([sys.executable, sys.argv[1], os.path.join(here, "spec.json"), big], check=True)
img = Image.open(big).convert("RGB").resize((1024, 1024), Image.LANCZOS)
img.save(os.path.join(here, "entry.png"), "PNG", optimize=True)
os.remove(big)
print("wrote entry.png", img.size, os.path.getsize(os.path.join(here, "entry.png")), "bytes")
