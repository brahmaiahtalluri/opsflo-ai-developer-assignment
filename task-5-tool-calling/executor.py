"""Validate the model's arguments, then run the matching function."""
import json

from pydantic import ValidationError

import functions
from schemas import TOOLS


def execute(name, raw_arguments):
    if name not in TOOLS:
        return {"tool_name": name, "status": "error", "error": "Unknown tool"}
    schema = TOOLS[name][0]
    try:
        arguments = schema.model_validate_json(raw_arguments)
    except ValidationError as error:
        problems = [f"{'.'.join(map(str, e['loc'])) or 'arguments'}: {e['msg']}" for e in error.errors()]
        return {"tool_name": name, "status": "error", "error": problems}
    result = getattr(functions, name)(**arguments.model_dump())
    return {"tool_name": name, "status": "success", "result": result}
