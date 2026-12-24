# Task 1: Intelligent Maintenance Agent

Takes a complaint, assigns category and priority, prints JSON and stores it in SQLite.

## Run
    python main.py --file sample_inputs/complaints.txt
    python main.py
    python main.py --list

No installation needed. Optional: copy `.env.example` to `.env` and add a Groq API key to use the LLM.
Without a key, keyword rules are used. The `method` field shows which one ran.

## Blocks
- `classifier.py`: LLM classification with rule-based fallback
- `models.py`: validates category and priority
- `database.py`: creates the table, inserts and reads records
- `prompt.py`: LLM instructions

## Priority logic (rules)
High: stoppage, fire, sparks, overheating, damaged wiring. Low: minor or routine wording. Otherwise Medium.

## Limitations
Rules miss synonyms and negations ("no smoke" still counts as smoke).
