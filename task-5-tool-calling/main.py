"""Usage: python main.py
          python main.py --file sample_inputs/queries.txt"""
import json
import sys
from pathlib import Path

from executor import execute
from llm_handler import chat, has_key
from logger import log
from schemas import tool_definitions

SYSTEM = ("You are a maintenance assistant. Call a tool only when the request needs it. "
          "Never invent missing values: ask the user for them. "
          "Pass the user's values unchanged, even if they look invalid. "
          "All amounts are in Indian rupees (₹).")


def run(query):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": query}]
    reply = chat(messages, tools=tool_definitions(), tool_choice="auto")
    calls = reply.get("tool_calls") or []
    executions = []

    if calls:
        messages.append({"role": "assistant", "content": reply.get("content") or "", "tool_calls": calls})
        for call in calls:
            name, arguments = call["function"]["name"], call["function"]["arguments"]
            outcome = execute(name, arguments)
            executions.append({"arguments": arguments, **outcome})
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(outcome)})
        # Second call: the model words the final answer from the tool results
        reply = chat(messages, tools=tool_definitions(), tool_choice="none")

    output = {"user_query": query,
              "model_decision": [c["function"]["name"] for c in calls] or "no_tool",
              "tool_executions": executions,
              "final_response": reply.get("content")}
    log(output)
    print(json.dumps(output, indent=4, ensure_ascii=False))
    return output


def safe_run(query):
    try:
        return run(query)
    except Exception as error:
        log({"user_query": query, "status": "error", "error": str(error)})
        print(f"Request failed: {error}")
        return {"user_query": query, "error": str(error)}


def main():
    if not has_key():
        sys.exit("Add your GROQ_API_KEY to the .env file first (see README).")
    if "--file" in sys.argv:
        lines = Path(sys.argv[sys.argv.index("--file") + 1]).read_text(encoding="utf-8").splitlines()
        results = [safe_run(line) for line in lines if line.strip()]
        Path("sample_outputs/results.json").write_text(json.dumps(results, indent=4), encoding="utf-8")
    else:
        while (query := input("Ask (or 'exit'): ").strip()).lower() != "exit":
            if query:
                safe_run(query)


if __name__ == "__main__":
    main()
