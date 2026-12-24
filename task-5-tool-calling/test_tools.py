"""Offline tests (no API key needed): python test_tools.py"""
from executor import execute

CASES = [
    ("calculate_downtime", '{"hours": 5, "cost_per_hour": 2000}', "success"),
    ("estimate_repair_cost", '{"parts_cost": 5000, "labor_cost": 3000}', "success"),
    ("generate_summary", '{"report_text": "Pump checked today. Seal leak found. Replace the seal."}', "success"),
    ("calculate_downtime", '{"hours": -2, "cost_per_hour": 2000}', "error"),
    ("calculate_downtime", '{"hours": "five", "cost_per_hour": 2000}', "error"),
    ("calculate_downtime", '{"hours": 5}', "error"),
    ("delete_database", "{}", "error"),
]

failed = 0
for name, arguments, expected in CASES:
    outcome = execute(name, arguments)
    passed = outcome["status"] == expected
    failed += not passed
    print("PASS" if passed else "FAIL", name, arguments, "->", outcome.get("result") or outcome.get("error"))
print(f"{len(CASES) - failed}/{len(CASES)} passed")
raise SystemExit(1 if failed else 0)
