"""Rebuild entry.png from spec.json (build-time only; main.ts just copies entry.png).

    python build.py <path-to-render_news4.py>

Runs the card-grid renderer directly at the contest's 1024x1024 cap, then runs
check_layout.py on the result and fails if any measurement is off.
"""

import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = os.path.join(here, "spec.json")
out = os.path.join(here, "entry.png")
subprocess.run([sys.executable, sys.argv[1], spec, out], check=True)
subprocess.run([sys.executable, os.path.join(here, "check_layout.py"), sys.argv[1], spec, out], check=True)
