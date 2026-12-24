# Task 5: Structured Tool Calling

The LLM picks a tool, Pydantic validates the arguments, Python runs it, and the model words the answer.

## Setup
    python -m pip install -r requirements.txt
Copy `.env.example` to `.env` and add a free key from https://console.groq.com/keys

## Run
    python test_tools.py                              (offline tests)
    python main.py --file sample_inputs/queries.txt   (saves sample_outputs/results.json)
    python main.py

Logs (decision, arguments, final response): `logs/execution_logs.jsonl`

## Blocks
- `functions.py`: the three tools
- `schemas.py`: strict validation and tool definitions
- `executor.py`: allow-listed execution, no eval
- `llm_handler.py`: API call
- `logger.py`: execution logs
