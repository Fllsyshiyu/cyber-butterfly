import os
from pathlib import Path
from typing import Optional

import requests
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5:0.5b")


def ask_model(prompt: str, system: Optional[str] = None, temperature: float = 0.7) -> str:
      payload = {
          "model": MODEL_NAME,
          "prompt": prompt,
          "stream": False,
          "options": {
              "temperature": temperature
          }
      }
      if system:
          payload["system"] = system

      response = requests.post(OLLAMA_URL, json=payload, timeout=120)
      response.raise_for_status()
      data = response.json()
      return data.get("response", "").strip()


def summarize_text(text: str) -> str:
      prompt = f"""
  请用一句简洁中文总结下面这段内容，尽量保留原意，不要空话，不要超过35个字。

  内容：
  {text}
  """
      return ask_model(prompt, temperature=0.3)