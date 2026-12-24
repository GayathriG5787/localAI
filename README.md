# Local AI — Exploring Small Language Models

A hands-on Python learning project exploring how to run and interact with a small language model (SLM) locally using **Ollama** and **Qwen 2.5 (3B)**.

This repository documents my initial journey from running a model in the terminal to integrating it into Python applications through the Ollama API, including non-streaming and streaming responses.

## Learning objectives

- Run a small language model locally with Ollama.
- Understand HTTP requests, JSON payloads and model responses.
- Build a command-line AI assistant using Python.
- Compare streaming and non-streaming generation.
- Explore the Ollama Python client and raw HTTP API.
- Experiment with model configuration using a Modelfile, system prompts and temperature.
- Handle HTTP errors and inspect streamed JSON responses.

## Project structure

```text
localAI/
├── app.py              # Interactive CLI with non-streaming responses
├── stream.py           # Interactive CLI with streaming responses
├── sample_request.py   # Fixed-prompt streaming HTTP example
├── package.py          # Fixed-prompt example using the Ollama Python client
├── Modelfile           # Custom model configuration experiment
├── requirements.txt    # HTTP client dependencies
└── .gitignore
```

## How it works

```text
User (terminal)
      |
      v
Python CLI (requests)
      |
      | HTTP POST /api/chat
      v
Ollama (localhost:11434)
      |
      v
Qwen 2.5:3B (local inference)
      |
      v
Python displays the generated response
```

## Prerequisites

- Python 3 and pip
- Ollama installed and running locally
- The `qwen2.5:3b` model downloaded

## Setup

### 1. Install and run the model

```bash
ollama run qwen2.5:3b
ollama list
```

Use `/bye` to exit the interactive Ollama session. Ensure the Ollama service is running before starting the Python scripts. On systems where it is not already running, start it with `ollama serve`.

### 2. Set up a Python environment

From the project directory (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\activate 
python -m pip install -r requirements.txt
```

## Running the examples

### Non-streaming CLI

```bash
python app.py
```

Enter a question and press Enter. Type `exit` to quit. The application waits for the full response before displaying it. It checks HTTP status and catches request exceptions.

### Streaming CLI

```bash
python stream.py
```

Enter a question to see the response appear incrementally. Type `exit` to quit. The script requests streaming from Ollama, reads response lines and parses each JSON object.

### Streaming HTTP example

```bash
python sample_request.py
```

Sends the fixed prompt `What is Python?` to the chat endpoint and prints streamed content as it arrives.

### Ollama Python client example

```bash
python package.py
```

Uses the `ollama` Python package and `client.generate()` with a fixed prompt, then prints the generated response.

## Streaming vs non-streaming

| Feature | Non-streaming (`app.py`) | Streaming (`stream.py`) |
|---|---|---|
| Ollama setting | `stream: false` | `stream: true` |
| Display | After the full response | Incrementally as chunks arrive |
| Parsing | One JSON response | Newline-delimited JSON objects |

## Modelfile experiment

The included `Modelfile` starts from `qwen2.5:3b`, sets temperature to `1`, and supplies a system message asking the model to answer as Mario.

```text
FROM qwen2.5:3b
PARAMETER temperature 1
SYSTEM """
You are Mario from Super Mario Bros. Answer as Mario, the assistant, only.
"""
```

To create and try a custom model:

```bash
ollama create mario -f Modelfile
ollama run mario
```

The Python scripts currently reference `qwen2.5:3b` directly. To use the custom model in a script, change its model name to `mario`. The Modelfile configures behavior; it does not retrain the base model.

## Offline usage

After installing the dependencies and downloading the model, the local inference examples can run without an internet connection. The Python scripts communicate with the local Ollama service at `http://localhost:11434`; they do not require a cloud AI API key. Initial installation and model downloads require internet access.

# Author

**Gayathri G**

Full Stack Developer

GitHub: https://github.com/GayathriG5787

LinkedIn: https://www.linkedin.com/in/gayathri-g-146442252