# Cyber Butterfly 🦋

一个基于本地 Ollama 的"赛博镜像" CLI 应用。

核心概念：在本地运行一个尽可能贴近你本人思考方式和表达风格的 AI 对话伴侣，用于日常复盘、记录想法和自我对话。

## 运行逻辑

每次对话时，系统会组装一个包含以下上下文的 Prompt 发给模型：

1. **稳定画像**（`data/profile.md`）—— 你的自我描述
2. **最近状态**（`data/recent_state.json`）—— AI 自动分析出的 current_focus / recent_patterns / tone_notes
3. **最近对话**（SQLite）—— 最近 6 轮对话历史
4. **当前输入** —— 你刚说的话

聊完后，系统会自动调用 LLM 重新分析所有记录，更新"最近的我"。

## 安装

```bash
# 1. 克隆项目
git clone <repo-url>
cd cyber-butterfly

# 2. 创建虚拟环境
python -m venv .venv
source .venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置环境变量
cp .env.example .env
# 编辑 .env，按需修改 OLLAMA_URL 和 OLLAMA_MODEL

# 5. 创建个人画像
cp data/profile.md.example data/profile.md
# 编辑 data/profile.md，写入你的自我描述

# 6. 确保本地 Ollama 已运行
ollama run qwen2.5:0.5b
```

## 使用

```bash
# 进入交互式聊天
python cli.py wake

# 记录一段今天的想法
python cli.py log

# 查看"最近的我"状态分析
python cli.py reflect

# 查看原始状态 JSON
python cli.py show-state
```

## 命令说明

| 命令 | 功能 |
|------|------|
| `wake` | 唤醒赛博镜像，进入持续对话模式 |
| `log` | 记录一段想法，AI 自动生成摘要 |
| `reflect` | 查看 AI 对你最近状态的总结 |
| `show-state` | 查看原始状态 JSON 数据 |

## 数据存储

- `data/cyber_me.db` — SQLite 数据库，保存所有对话和日志
- `data/recent_state.json` — AI 生成的动态状态摘要
- `data/profile.md` — 你的稳定自我画像

这些数据文件已被 `.gitignore` 排除，不会上传到 GitHub。

## 依赖

- Python 3.9+
- [Ollama](https://ollama.com/)（本地运行）
- 见 `requirements.txt`

## License

MIT
