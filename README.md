# Agentic AI Chatbot (LangGraph + Ollama/Gemini)

Simple CLI chatbot built with LangGraph and LangChain, with support for:

- Ollama (local)
- Google Gemini

## Prerequisites

- Python 3.10+
- Ollama installed and running (only for Ollama provider)
- Google API key (only for Gemini provider)

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Configuration via .env

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

The `.env` file uses `KEY=value` format, one variable per line:

```
MODEL_PROVIDER=google
GOOGLE_API_KEY=your_key_here
```

The app loads it automatically on startup — no need to set variables inline.

---

## Run with Ollama

In a separate terminal:

```bash
ollama serve
```

Pull the model used by this project:

```bash
ollama pull llama3:8b
```

Run the app:

```bash
MODEL_PROVIDER=ollama MODEL_NAME=llama3:8b python main.py
```

## Run with Google Gemini

Set your API key and run:

```bash
MODEL_PROVIDER=google GOOGLE_API_KEY=your_api_key MODEL_NAME=gemini-1.5-flash python main.py
```

Type `quit`, `exit`, or `q` to stop.

## Troubleshooting

- `Connection refused`: Ollama server is not running (`ollama serve`).
- `model not found`: Pull it first (`ollama pull llama3:8b`).
- `No module named ...`: Activate your venv and reinstall dependencies.
- `GOOGLE_API_KEY is required`: Set `GOOGLE_API_KEY` when `MODEL_PROVIDER=google`.
