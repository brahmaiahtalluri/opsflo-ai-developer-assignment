"""Web page for both tasks. Local run: py -m streamlit run app.py"""
import os
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
sys.path[:0] = [str(ROOT / "task-5-tool-calling"), str(ROOT / "task-1-maintenance-agent")]

# Use the key from Streamlit Secrets when published (locally, .env is used)
try:
    for name in ("GROQ_API_KEY", "GROQ_MODEL"):
        if name in st.secrets:
            os.environ[name] = st.secrets[name]
except FileNotFoundError:
    pass

from classifier import classify          # Task 1
from database import fetch_all, save     # Task 1
from llm_handler import has_key          # Task 5
from main import run                     # Task 5

st.set_page_config(page_title="OpsFlo Assignment")
st.title("OpsFlo AI Developer Assignment")
task1, task5 = st.tabs(["Task 1: Maintenance Agent", "Task 5: Tool Calling"])

with task1:
    complaint = st.text_input("Maintenance complaint", "Motor wiring is damaged", max_chars=500)
    if st.button("Classify and save") and complaint.strip():
        record = classify(complaint.strip())
        st.json({"id": save(record), **record.to_dict()})
    st.subheader("Stored records")
    rows = [dict(zip(("id", "complaint", "category", "priority", "created_at (UTC)"), row))
            for row in fetch_all()]
    st.dataframe(rows)
    st.caption("Demo database: shared by all visitors and reset when the app restarts.")

with task5:
    query = st.text_input("Request", "Calculate 5 hours of downtime at 2000 rupees per hour", max_chars=1000)
    if st.button("Run") and query.strip():
        if not has_key():
            st.error("GROQ_API_KEY is not set.")
        else:
            try:
                output = run(query.strip())
                st.success(output["final_response"])
                st.write("Model decision, arguments and result")
                st.json(output)
            except Exception as error:
                st.error(f"Request failed: {error}")
