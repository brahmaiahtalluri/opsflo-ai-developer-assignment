"""Structured output format and validation."""
from dataclasses import asdict, dataclass

CATEGORIES = ("Electrical", "Mechanical", "Sensor", "Unknown")
PRIORITIES = ("Low", "Medium", "High")


@dataclass
class Complaint:
    complaint: str
    category: str
    priority: str
    method: str  # "llm" or "rules"

    def __post_init__(self):
        if not self.complaint.strip():
            raise ValueError("Complaint cannot be empty")
        if self.category not in CATEGORIES:
            raise ValueError(f"Invalid category: {self.category}")
        if self.priority not in PRIORITIES:
            raise ValueError(f"Invalid priority: {self.priority}")

    def to_dict(self):
        return asdict(self)
