# Agentic AI Mini-Project

Small multi-agent demo implementing two simple agents:
- **Agent A**: parses a user request, decomposes it into tasks, and compiles the final response.
- **Agent B**: executes single tasks (e.g., fetch weather) and returns structured results.

This project demonstrates:
- Rule-based summarization (no external AI required).
- Optional OpenAI integration for LLM-powered summarization.
- Graceful fallback to sample data when API keys are missing.

## Features
- Task decomposition and orchestration.
- Task execution with live API or sample data fallback.
- Pluggable summarizer: rule-based by default, OpenAI optional.
- Minimal, easy-to-read code suitable for learning or extension.

## Requirements
- Python 3.9+
- pip

## Quickstart

1. Clone repository and change to project directory:
   ```powershell
   git clone <repo-url-or-zip>
   cd "Agentic-AI-Mini-Project"
   ```

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. (Optional) Set API keys as environment variables:
   - OPENWEATHER_API_KEY — (optional) OpenWeatherMap API key for live weather.
   - OPENAI_API_KEY — (optional) OpenAI key for LLM summarization.

   On Windows PowerShell:
   ```powershell
   $env:OPENWEATHER_API_KEY = "your_openweather_key"
   $env:OPENAI_API_KEY = "your_openai_key"
   ```

## Run

From the project root use the module entry (preferred) to avoid relative import issues:
```powershell
python -m src.main
```

You can also run the script directly (adjust imports may be required):
```powershell
python src/main.py
```

# The program runs an interactive prompt. Example requests:
- Get the current weather in New York and give me a short summary.
- Weather in London and summarize.

## Usage (programmatic)
Import and call the helper in tests or scripts:
```python
from src.main import run_demo
result = run_demo("What's the weather in New York?")
```

## Configuration / Behavior
- If OPENWEATHER_API_KEY is missing, Agent B uses sample data in /samples.
- If OPENAI_API_KEY is present, the system uses the LLM summarizer; otherwise a rule-based summarizer is used.

## Project layout
- src/agent_a.py — orchestrator (parses requests, composes responses)
- src/agent_b.py — task executor (fetches weather or uses sample data)
- src/utils.py — helpers and rule-based summarizer
- src/main.py — CLI / demo entrypoint
- samples/ — example API responses used as fallback

## Contributing
Contributions welcome. Open an issue or PR with a clear description and tests if applicable.