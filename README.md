# MAHI AI — AI-Powered Cybersecurity Assistant

MAHI AI is a Python-based AI cybersecurity assistant that uses a locally running Large Language Model (LLM) to interpret security findings and automate login log analysis.

## Features

- Local AI integration using Ollama.
- Qwen 3.5 4B language model.
- Python-based security log analysis.
- Detection of repeated failed login attempts.
- CRITICAL, HIGH and LOW severity classification.
- AI tool calling with an explicit tool allowlist.
- Local log-file processing.

## Technology Stack

- Python
- Ollama
- Qwen 3.5 4B
- JSON
- Regular Expressions
- Git and GitHub

## Project Structure

```text
MAHI-AI/
├── main.py
├── security_tools.py
├── login.log
├── README.md
└── .gitignore
```

## Installation

Install Ollama and Python 3, then download the model:

```bash
ollama pull qwen3.5:4b
```

Install the Python dependency:

```bash
pip install ollama
```

## Run the Project

```bash
python main.py
```

Ask MAHI AI:

```text
Analyse the login security logs.
```

Type `exit` to stop.

## Security Features

- Python performs the actual log analysis.
- AI interprets the returned findings.
- Only explicitly approved tools are permitted.
- No automatic IP blocking.
- Findings are indicators for investigation, not proof of compromise.

## Future Improvements

- AI-generated incident reports.
- Phishing email analysis.
- AI-powered threat detection.
- Secure RAG-based threat intelligence.

## Disclaimer

Educational and defensive cybersecurity project. Use synthetic or anonymised logs. Do not upload sensitive production logs.
