"""Load environment variables and the supplier config. No secrets live in code."""
import json
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()  # reads .env (git-ignored)

ROOT = Path(__file__).resolve().parent.parent


def env(key: str, default: str | None = None) -> str | None:
    return os.environ.get(key, default)


def load_suppliers() -> dict:
    with open(ROOT / "config" / "suppliers.json") as f:
        return json.load(f)


# Credentials are read from env, never hard-coded.
SUPPLIER_USERNAME = env("SUPPLIER_USERNAME")
SUPPLIER_PASSWORD = env("SUPPLIER_PASSWORD")
SUPPLIER_LOGIN_URL = env("SUPPLIER_LOGIN_URL")

STEEL_API_KEY = env("STEEL_API_KEY")          # optional
JEV_API_KEY = env("JEV_API_KEY")              # optional
OLLAMA_URL = env("OLLAMA_URL", "http://localhost:11434")
QWEN_MODEL = env("QWEN_MODEL", "qwen2.5")
DOWNLOAD_DIR = Path(env("DOWNLOAD_DIR", "./downloads"))
