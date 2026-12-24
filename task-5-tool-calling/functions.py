"""The three tools. Plain Python, no AI needed to run them."""
import re

KEYWORDS = ("fail", "fault", "replace", "stop", "leak", "overheat", "damage", "repair", "vibrat", "urgent")


def calculate_downtime(hours, cost_per_hour):
    return {"total_cost": round(hours * cost_per_hour, 2)}


def estimate_repair_cost(parts_cost, labor_cost):
    return {"repair_cost": round(parts_cost + labor_cost, 2)}


def generate_summary(report_text):
    """Extractive summary: keep the two sentences with the most fault keywords."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", report_text.strip()) if s.strip()]
    ranked = sorted(range(len(sentences)),
                    key=lambda i: -sum(word in sentences[i].lower() for word in KEYWORDS))
    return {"summary": " ".join(sentences[i] for i in sorted(ranked[:2]))}
