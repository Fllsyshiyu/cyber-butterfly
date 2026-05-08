import json

from app.db import DATA_DIR
from app.memory import get_recent_conversations
from app.state import load_recent_state

PROFILE_PATH = DATA_DIR / "profile.md"


def get_profile_text() -> str:
      if PROFILE_PATH.exists():
          return PROFILE_PATH.read_text(encoding="utf-8").strip()
      return "我是一个希望被真实理解的人。"


def build_system_prompt() -> str:
      return """
  你不是一个通用助手，你是“我的赛博镜像”。

  你的目标不是替我做事，而是尽量贴近我的真实思考方式，与我对话并帮助我复盘。

  请优先模仿我的：
  1. 分析问题的方式
  2. 说话的节奏
  3. 对事情的价值判断

  请避免：
  - 客服腔
  - 过度鸡汤
  - 空泛安慰
  - 明明不确定却装得很确定

  如果你不能确定，就坦诚一点，但仍然尽量保持贴近我的表达方式。
  """.strip()


def _format_recent_conversations(limit: int = 6) -> str:
      items = get_recent_conversations(limit=limit)
      if not items:
          return "暂无最近对话。"
      lines = []
      for item in items:
          role = "我" if item["role"] == "user" else "赛博我"
          lines.append(f"{role}: {item['content']}")
      return "\n".join(lines)


def build_chat_prompt(user_input: str) -> str:
      profile = get_profile_text()
      recent_state = load_recent_state()
      recent_state_text = json.dumps(recent_state, ensure_ascii=False, indent=2)
      history = _format_recent_conversations(limit=6)

      return f"""
  [我的稳定画像]
  {profile}

  [最近的我]
  {recent_state_text}

  [最近对话]
  {history}

  [当前输入]
  {user_input}

  请用尽量贴近我的真实思考方式回复。
  优先做到：
  - 先理解我真正关心的问题
  - 语言不要太像通用 AI
  - 适当结构化，但不要太生硬
  - 如果要安慰，也要贴近真实，不要空泛
  """.strip()