"""Rehearse from a clean copy, including a fresh Python environment."""
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temp:
    root = Path(temp)
    paths = subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard", "-z"])
    for name in paths.decode().split("\0"):
        if name:
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(name, target)
    for command in (["uv", "venv", "--python", "3.12"],
                    ["uv", "pip", "install", "-r", "tools/requirements.txt"],
                    ["make", "scratch"], ["make", "doctor"],
                    ["make", "check", "CONFIG=tests/fixtures/undergraduate.json"],
                    ["make", "release"]):
        subprocess.run(command, cwd=root, check=True)
