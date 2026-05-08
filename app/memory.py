from app.db import get_conn


def save_entry(kind: str, content: str, summary: str = ""):
      with get_conn() as conn:
          conn.execute(
              "INSERT INTO entries (kind, content, summary) VALUES (?, ?, ?)",
              (kind, content, summary),
          )
          conn.commit()


def save_conversation(role: str, content: str):
      with get_conn() as conn:
          conn.execute(
              "INSERT INTO conversations (role, content) VALUES (?, ?)",
              (role, content),
          )
          conn.commit()


def get_recent_entries(limit: int = 10):
      with get_conn() as conn:
          rows = conn.execute(
              "SELECT * FROM entries ORDER BY id DESC LIMIT ?",
              (limit,),
          ).fetchall()
      return [dict(row) for row in reversed(rows)]


def get_recent_conversations(limit: int = 6):
      with get_conn() as conn:
          rows = conn.execute(
              "SELECT * FROM conversations ORDER BY id DESC LIMIT ?",
              (limit,),
          ).fetchall()
      return [dict(row) for row in reversed(rows)]