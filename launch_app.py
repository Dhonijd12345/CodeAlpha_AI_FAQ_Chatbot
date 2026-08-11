import os
import socket
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URL = "http://localhost:8501"
PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"


def port_open(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1)
        return sock.connect_ex((host, port)) == 0


def wait_for_server(url: str, timeout: int = 30) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2) as response:
                return response.status < 500
        except Exception:
            time.sleep(1)
    return False


if __name__ == "__main__":
    if port_open("127.0.0.1", 8501):
        print("Streamlit app already running at", URL)
        webbrowser.open(URL)
        sys.exit(0)

    print("Starting Streamlit app...")
    cmd = [str(PYTHON), "-m", "streamlit", "run", "app.py", "--server.headless", "true", "--server.port", "8501"]
    subprocess.Popen(cmd, cwd=ROOT, shell=False)

    if wait_for_server(URL):
        webbrowser.open(URL)
        print("Opened", URL)
    else:
        print("Server did not become ready in time.")
        sys.exit(1)
