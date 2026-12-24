"""Minimal Groq API client using only the Python standard library."""
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

URL = "https://api.groq.com/openai/v1/chat/completions"


def load_env():
    """Read KEY=value lines from the .env file next to this script."""
    env_file = Path(__file__).with_name(".env")
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            if "=" in line and not line.strip().startswith("#"):
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def has_key():
    load_env()
    return os.environ.get("GROQ_API_KEY", "") not in ("", "paste_your_key_here")


def chat(messages, **options):
    """Send messages to the model and return its reply message."""
    load_env()
    body = {"model": os.environ.get("GROQ_MODEL", "openai/gpt-oss-20b"),
            "messages": messages, "temperature": 0, **options}
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}",
                 "Content-Type": "application/json",
                 "User-Agent": "opsflo-assignment/1.0"},
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)["choices"][0]["message"]
        except urllib.error.HTTPError as error:
            wait = float(error.headers.get("retry-after") or 20)
            if error.code != 429 or attempt == 3 or wait > 90:
                detail = error.read().decode(errors="replace")[:500]
                raise RuntimeError(f"HTTP {error.code}: {detail}") from error
            print(f"Rate limit reached. Waiting {wait:.0f} seconds...")
            time.sleep(wait)
