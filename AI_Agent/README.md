# Minimal Python AI Agent

A tiny OpenAI-based agent that reads user input and prints model responses.
It demonstrates how to wire a small command-line loop to an OpenAI model and process text interaction.

## Requirements

- Python 3.8+
- `pipenv` installed or `python -m pip install pipenv`
- Set `OPENAI_API_KEY` in your environment

## Setup

```bash
python -m pip install pipenv
python -m pipenv install
```

## Run

```bash
python -m pipenv run python minimal_agent.py
```

## Notes

- The script uses `gpt-4o-mini` by default.
- Type `quit` or `exit` to stop.
