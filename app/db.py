from pathlib import Path
import sqlite3

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
DB_PATH = DATA_DIR / "cyber_me.db"


def get_conn():
      DATA_DIR.mkdir(parents=True, exist_ok=True)
      conn = sqlite3.connect(DB_PATH)
      conn.row_factory = sqlite3.Row
      return conn


def init_db():
      with get_conn() as conn:
          conn.execute("""
              CREATE TABLE IF NOT EXISTS entries (
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                  kind TEXT NOT NULL,
                  content TEXT NOT NULL,
                  summary TEXT DEFAULT ''
              )
          """)
          conn.execute("""
              CREATE TABLE IF NOT EXISTS conversations (
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                  role TEXT NOT NULL,
                  content TEXT NOT NULL
              )
          """)
          conn.commit()