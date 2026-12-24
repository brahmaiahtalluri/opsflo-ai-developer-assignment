"""Strict argument validation and the tool definitions sent to the LLM."""
from pydantic import BaseModel, ConfigDict, Field


class Strict(BaseModel):
    # No type coercion, no unknown fields, no infinity or NaN
    model_config = ConfigDict(strict=True, extra="forbid", allow_inf_nan=False)


class DowntimeInput(Strict):
    hours: float = Field(ge=0, description="Downtime duration in hours")
    cost_per_hour: float = Field(ge=0, description="Cost per hour of downtime")


class RepairInput(Strict):
    parts_cost: float = Field(ge=0, description="Cost of parts")
    labor_cost: float = Field(ge=0, description="Cost of labour")


class SummaryInput(Strict):
    report_text: str = Field(min_length=10, description="Full maintenance report text")


TOOLS = {
    "calculate_downtime": (DowntimeInput, "Calculate total equipment downtime cost."),
    "estimate_repair_cost": (RepairInput, "Calculate total repair expense from parts and labour."),
    "generate_summary": (SummaryInput, "Summarize a maintenance report."),
}


def parameters(schema):
    """JSON schema without minimums, so invalid values reach our validator."""
    result = schema.model_json_schema()
    for field in result["properties"].values():
        field.pop("minimum", None)
    return result


def tool_definitions():
    return [{"type": "function",
             "function": {"name": name, "description": description,
                          "parameters": parameters(schema)}}
            for name, (schema, description) in TOOLS.items()]
