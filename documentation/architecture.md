# Architecture
```mermaid
flowchart LR
  subgraph Task1
    A[Complaint] --> B[LLM or rules] --> C[Validation] --> D[(SQLite)] --> E[JSON output]
  end
  subgraph Task5
    F[Query] --> G[LLM picks tool] --> H[Pydantic validation] --> I[Python function] --> J[LLM answer and log]
  end
```
