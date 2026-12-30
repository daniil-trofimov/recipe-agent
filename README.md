# Recipe Agent

A rule-based agent that finds recipes from the ingredients you have.

## What it does

You enter a list of ingredients (e.g. `chicken, rice, onion`). The agent parses the input, searches the recipe database, scores each recipe by how many ingredients match, and returns the best option along with what is missing. Everything runs on plain Python rules — no LLM, no external API.

## How it works

The project is split into four modules:

- `recipes.py` — database of 24 recipes (ingredients + description)
- `parser.py` — turns the user input string into a clean list of ingredients
- `matcher.py` — evaluates and ranks recipes by match score
- `agent.py` — runs the pipeline (parse → find → choose) and logs every step to a Pandas DataFrame
- `app.py` — Streamlit web interface

## How to run

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```
