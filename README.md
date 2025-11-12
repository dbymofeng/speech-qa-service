providers_core - final production package

Structure:
providers_core/
├── main.py
├── asr/
├── llm/
├── tts/
└── utils/

Usage:
- Set env vars:
  QWEN_API_URL, QWEN_API_KEY (for LLM)
  WHISPER_MODEL (optional)

- Run as CLI:
  python main.py --input input.wav --out out.wav

- Run as service:
  uvicorn main:app --host 0.0.0.0 --port 8000
