# 🎓 University Survival AI

A funny-but-professional multi-agent university crisis assistant built with **Streamlit**, **LangGraph**, and the **Groq API**.

## Features

- Gatekeeper agent routes university-related messages and rejects unrelated requests.
- Category agent identifies the type of university problem.
- Professor agent gives an academic reality check.
- Excuse Detective examines the situation with playful skepticism.
- Roast agent produces a friendly roast with selectable intensity.
- Motivation agent suggests a small first step.
- Survival Planner creates a practical action plan.
- Streamlit dashboard displays the report and individual agent notes.

## Architecture

```text
Student problem
      |
  Gatekeeper
   /      \
Other    University
 |            |
Reply      Category
              |
          Professor
              |
          Detective
              |
            Roast
              |
          Motivation
              |
        Survival Planner
              |
        Final report
```

The workflow is deliberately explicit and easy to extend, following the original project's separation of `app.py`, `agents.py`, and `workflow.py`.

## Requirements

- Python 3.10 or newer
- A Groq API key
- Internet connection

## Windows setup (PowerShell)

Open PowerShell in the project folder:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once for the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Configure Groq

1. Copy `.env.example` to `.env`.
2. Open `.env`.
3. Replace `your_groq_api_key_here` with your key from https://console.groq.com/keys.
4. Keep `.env` private. It is excluded by `.gitignore`.

The app reads Streamlit Cloud secrets automatically. For local execution, export the variables in PowerShell:

```powershell
$env:GROQ_API_KEY="your_actual_key"
$env:GROQ_MODEL="openai/gpt-oss-20b"
```

Or use a local Streamlit secrets file:

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_actual_key"
GROQ_MODEL = "openai/gpt-oss-20b"
```

Do not commit this file.

## Run the application

```powershell
streamlit run app.py
```

Streamlit will print a local URL, normally `http://localhost:8501`.

## Run tests

```powershell
pip install pytest
pytest -q
```

## Deploy to Streamlit Community Cloud

1. Push the project to a GitHub repository (do not upload `.env`).
2. Create a Streamlit Community Cloud app pointing to `app.py`.
3. In App settings → Secrets, add:

```toml
GROQ_API_KEY = "your_actual_key"
GROQ_MODEL = "openai/gpt-oss-20b"
```

4. Deploy.

## Model and API notes

- Default model: `openai/gpt-oss-20b`.
- Override it with `GROQ_MODEL` if the model is unavailable on your Groq account.
- One normal university request uses six model calls: gatekeeper, category, four specialist agents, and planner (seven calls total). Off-topic requests use one call.
- Groq rate limits and model availability depend on your account.
- The API key is read from environment variables or Streamlit secrets and is never written into source files.

## Project structure

```text
university_survival_ai/
├── app.py
├── agents.py
├── workflow.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── tests/
    └── test_agents.py
```

## Safety and integrity

The application is for study support and entertainment. It should not generate fabricated excuses, encourage cheating or plagiarism, or replace official academic advice.
