"""Inicia a interface a partir da pasta do projeto."""
import os
from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    environment = os.environ.copy()
    environment.setdefault("PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION", "python")
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", "app.py", "--server.fileWatcherType", "none"],
        cwd=Path(__file__).resolve().parent,
        env=environment,
        check=True,
    )
