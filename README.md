# 🤖 AutoGen Multi-Agent Idea Generator

This project uses Microsoft AutoGen to dynamically create AI agents that generate and refine startup ideas.

## 🚀 Features
- Dynamic agent creation (agent1.py, agent2.py, ...)
- Multi-agent collaboration
- Agentic AI idea generation
- Groq LLM integration

## 🛠 Tech Stack
- Python
- AutoGen (Microsoft)
- Groq API (LLMs)
- Asyncio

## ⚙️ How it works
1. Creator agent generates new agent code
2. Agents are dynamically registered
3. Each agent generates business ideas
4. Agents optionally refine each other's ideas

## ▶️ Run
```bash
uv run world.py
