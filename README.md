# Local LangChain AI Agent

A lightweight Python CLI assistant powered by LangChain and an OpenAI-compatible LLM server such as LM Studio. The agent can look up Wikipedia summaries, calculate basic math expressions, check the local date and time, and return a structured Pydantic response.

## Features

- **Local LLM inference:** Connects to LM Studio or another OpenAI-compatible endpoint.
- **Wikipedia search:** Uses the `search_tool` LangChain tool to find relevant Wikipedia summaries.
- **Arithmetic calculator:** Uses the `calculator_tool` to evaluate basic math expressions.
- **Date and time awareness:** Uses the `get_current_date` tool to get the current local date and time.
- **Structured output:** Validates responses with Pydantic fields for `answer`, `sources`, and `tools_used`.

## Project Structure

```text
local-langchain-agent/
├── main.py
├── tools.py
├── .env.example
├── .env
└── README.md
```

## Prerequisites

- Python 3.10 or newer
- LM Studio with a tool-calling capable model downloaded, such as `qwen/qwen3.5-9b`

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/varshithrajbasa/local-langchain-agent.git
cd local-langchain-agent
```

### 2. Create and activate a virtual environment

#### Windows (PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install langchain langchain-openai langchain-classic langchain-community pydantic python-dotenv wikipedia
```

### 4. Configure environment variables

Copy `.env.example` to `.env`, then update it for your LM Studio server:

```dotenv
OPENAI_BASE_URL=http://127.0.0.1:1234/v1
OPENAI_API_KEY=lm-studio
OPENAI_MODEL=qwen/qwen3.5-9b
```

On Windows, copy the file with:

```powershell
Copy-Item .env.example .env
```

On macOS/Linux:

```bash
cp .env.example .env
```

To use a different OpenAI-compatible server or an API provider, change `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_MODEL` as needed.

## Run with LM Studio

1. Start LM Studio and open the **Developer** (Local Server) tab.
2. Load a tool-calling capable model, such as `qwen/qwen3.5-9b`.
3. Start the local server and verify it is listening at `http://127.0.0.1:1234`.

Optionally, verify the server status:

```bash
lms server status
```

Run the agent:

```bash
python main.py
```

## Example Usage

```text
Hi, How can I help you? What is (25 * 14) + 50, and what is today's date?
answer='(25 * 14) + 50 equals 400, and today is December 23, 2026.' sources=[] tools_used=['calculator_tool', 'get_current_date']

Answer: (25 * 14) + 50 equals 400, and today is December 23, 2026.
```