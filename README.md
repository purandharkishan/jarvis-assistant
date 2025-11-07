# Jarvis — Personal AI Assistant (Text, Voice & Automation)

A modular, voice-enabled, extensible AI assistant inspired by J.A.R.V.I.S from Iron Man.
Built in Python + Whisper + OpenAI API + Home Assistant integration.

### 🚀 Features
- **Voice interaction** with Whisper (STT) + pyttsx3 (TTS)
- **LLM reasoning** using OpenAI GPT models (function calling)
- **Local actions** (open browser, get weather)
- **Smart Home integration** (Home Assistant API)
- **Dockerized + CI/CD deployment** to VPS
- **Auditing** (action logs)
- **Expandable tools system)

---

## 🧭 Quick Start (Local)

```bash
git clone https://github.com/yourusername/jarvis
cd jarvis
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# fill in API keys and HA details
python step1_dispatch.py
```

Run the LLM version:
```bash
python step2_llm.py
```

Run with voice:
```bash
python step3_voice.py
```

---
