import json

import typer
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from app.db import init_db
from app.memory import save_conversation, save_entry
from app.model import MODEL_NAME, ask_model, summarize_text
from app.prompts import build_chat_prompt, build_system_prompt
from app.state import ensure_state_file, load_recent_state, refresh_recent_state

app = typer.Typer()
console = Console()


def bootstrap():
      init_db()
      ensure_state_file()


@app.command()
def wake():
      """唤醒赛博自己，进入聊天模式"""
      bootstrap()
      console.print(
          Panel.fit(
              f"cyber butterfly 已唤醒\n模型: {MODEL_NAME}\n输入 exit 退出",
              title="cyber-me",
              border_style="magenta",
          )
      )

      while True:
          user_input = Prompt.ask("[bold cyan]you[/bold cyan]").strip()
          if not user_input:
              continue
          if user_input.lower() in {"exit", "quit", "q"}:
              console.print("[yellow]已退出。[/yellow]")
              break

          try:
              prompt = build_chat_prompt(user_input)
              response = ask_model(prompt, system=build_system_prompt())
          except Exception as exc:
              console.print(f"[red]模型调用失败：{exc}[/red]")
              continue

          console.print(
              Panel(
                  response,
                  title="cyber-me",
                  border_style="green",
              )
          )

          save_conversation("user", user_input)
          save_conversation("assistant", response)
          refresh_recent_state()


@app.command()
def log():
      """记录一段今天的想法"""
      bootstrap()
      text = Prompt.ask("[bold cyan]输入今天的一段想法[/bold cyan]").strip()
      if not text:
          console.print("[red]没有输入内容。[/red]")
          raise typer.Exit()

      try:
          summary = summarize_text(text)
      except Exception:
          summary = "今天记录了一段新的想法。"

      save_entry("log", text, summary)
      state = refresh_recent_state()

      console.print("[green]已保存。[/green]")
      console.print(f"[bold]摘要：[/bold]{summary}")
      console.print("[bold]最近关注点：[/bold]")
      for item in state.get("current_focus", []):
          console.print(f"- {item}")


@app.command()
def reflect():
      """更新并查看最近状态"""
      bootstrap()
      state = refresh_recent_state()

      console.print(Panel("最近的你", border_style="blue"))
      console.print("[bold]current_focus[/bold]")
      for item in state.get("current_focus", []):
          console.print(f"- {item}")

      console.print("\n[bold]recent_patterns[/bold]")
      for item in state.get("recent_patterns", []):
          console.print(f"- {item}")

      console.print("\n[bold]tone_notes[/bold]")
      for item in state.get("tone_notes", []):
          console.print(f"- {item}")

      console.print(f"\n[dim]updated_at: {state.get('updated_at', '')}[/dim]")


@app.command("show-state")
def show_state():
      """直接查看 recent_state.json"""
      bootstrap()
      state = load_recent_state()
      console.print_json(json.dumps(state, ensure_ascii=False))


if __name__ == "__main__":
      app()