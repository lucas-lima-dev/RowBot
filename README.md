# RowBot

A voice-enabled conversational data analysis agent powered by LangChain and OpenAI.

## Overview

RowBot lets you query a CSV dataset using your voice. Speak a question, and RowBot transcribes it with Whisper, runs it through a LangChain pandas agent, and reads the answer back to you using OpenAI TTS — all triggered by a single hotkey.

## Features

- Voice input via OpenAI Whisper (speech-to-text)
- Natural language data analysis using a LangChain pandas DataFrame agent
- Voice output via OpenAI TTS (text-to-speech)
- Push-to-talk interface triggered by the `<cmd>` key
- Modular architecture — each concern is isolated in its own module

## Requirements

- Python >= 3.10
- OpenAI API key
- `uv` package manager

## Installation

1. Clone the repository:

```bash
git clone https://github.com/lucas-lima-dev/RowBot.git
cd RowBot
```

2. Install dependencies:

```bash
uv sync
```

3. Create a `.env` file with your OpenAI API key:

```bash
echo "OPENAI_API_KEY=your-api-key-here" > .env
```

## Usage

```bash
uv run python main.py
```

Press `<cmd>` to start recording. Press `<cmd>` again to stop — RowBot will transcribe your question, query the dataset, and speak the answer.

## Project Structure

```
RowBot/
├── main.py                  # Entry point
├── pyproject.toml           # Dependencies and project metadata
├── df_rent.csv              # Sample rental dataset
└── rowbot/
    ├── __init__.py          # Package version
    ├── config.py            # Environment loading and API key validation
    ├── agent.py             # DataFrame agent creation and querying
    ├── hotkey.py            # Global hotkey listener
    ├── voice.py             # TalkingLLM orchestrator
    └── audio/
        ├── recorder.py      # Microphone capture and WAV saving
        ├── transcriber.py   # Whisper speech-to-text
        └── synthesizer.py   # OpenAI TTS and audio playback
```

## Contributing

Contributions are welcome. Please open a pull request with a clear description of your changes.

## License

This project is open source and available under the MIT License.

## Author

[Lucas Lima](https://github.com/lucas-lima-dev)
