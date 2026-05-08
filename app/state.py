import json
import re
from datetime import datetime

from app.db import DATA_DIR
from app.memory import get_recent_entries, get_recent_conversations
from app.model import ask_model

STATE_PATH = DATA_DIR / "recent_state.json"

DEFAULT_STATE = {
      "updated_at": "",
      "current_focus": [],
      "recent_patterns": [],
      "tone_notes": []
  }


def ensure_state_file():
      DATA_DIR.mkdir(parents=True, exist_ok=True)
      if not STATE_PATH.exists():
          save_recent_state(DEFAULT_STATE.copy())


def load_recent_state():
      ensure_state_file()
      try:
          return json.loads(STATE_PATH.read_text(encoding="utf-8"))
      except Exception:
          return DEFAULT_STATE.copy()


def save_recent_state(state: dict):
      DATA_DIR.mkdir(parents=True, exist_ok=True)
      STATE_PATH.write_text(
          json.dumps(state, ensure_ascii=False, indent=2),
          encoding="utf-8"
      )


def _extract_json(text: str):
      match = re.search(r"\{.*\}", text, re.S)
      if not match:
          return None
      try:
          return json.loads(match.group(0))
      except Exception:
          return None


def refresh_recent_state():
      entries = get_recent_entries(limit=10)
      conversations = get_recent_conversations(limit=10)
      user_messages = [x["content"] for x in conversations if x["role"] == "user"]

      source_parts = []
      for item in entries:
          source_parts.append(f"[记录] {item['content']}")
      for text in user_messages:
          source_parts.append(f"[对话] {text}")

      if not source_parts:
          state = DEFAULT_STATE.copy()
          state["updated_at"] = datetime.now().isoformat(timespec="seconds")
          save_recent_state(state)
          return state

      source_text = "\n".join(source_parts)

      prompt = f"""
  请基于下面这些最近输入，总结“最近的我”的状态。

  只输出一个 JSON 对象，不要解释，不要 markdown。
  格式必须严格如下：
  {{
    "current_focus": ["", "", ""],
    "recent_patterns": ["", "", ""],
    "tone_notes": ["", "", ""]
  }}

  要求：
  1. 每个字段最多 3 条
  2. 尽量短句
  3. 贴近原始内容，不要空话
  4. 如果某项不够 3 条，可以少于 3 条

  最近输入：
  {source_text}
  """

      response = ask_model(prompt, temperature=0.2)
      parsed = _extract_json(response)

      if not parsed:
          state = {
              "updated_at": datetime.now().isoformat(timespec="seconds"),
              "current_focus": ["最近正在整理和表达自己的思考"],
              "recent_patterns": ["更关注真实自我而不是表面功能"],
              "tone_notes": ["表达偏直接，重视本质和可行性"]
          }
      else:
          state = {
              "updated_at": datetime.now().isoformat(timespec="seconds"),
              "current_focus": parsed.get("current_focus", [])[:3],
              "recent_patterns": parsed.get("recent_patterns", [])[:3],
              "tone_notes": parsed.get("tone_notes", [])[:3],
          }

      save_recent_state(state)
      return state