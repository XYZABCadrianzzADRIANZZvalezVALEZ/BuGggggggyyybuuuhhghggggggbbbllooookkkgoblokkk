import subprocess
from pathlib import Path

subprocess.run(["node", str(Path(__file__).parent / "bug.js")])
