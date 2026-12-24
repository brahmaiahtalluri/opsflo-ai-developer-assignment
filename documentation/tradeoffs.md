# Trade-offs
- SQLite over PostgreSQL: no server to install.
- Rule fallback: runs without a key, but is less flexible than the LLM.
- Direct HTTP calls over LangChain/SDK: fewer dependencies, but retries are not built in.
- Extractive summary over LLM summary: predictable and offline, but less fluent.
- Groq free tier: no cost, but rate limited.
