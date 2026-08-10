# Genesis Agent

> A production-style AI Agent built from first principles using Python and a local LLM.

Genesis Agent is my flagship AI Engineering portfolio project, built while pursuing my M.Tech in Artificial Intelligence & Machine Learning.

The objective is **not** to build another chatbot.

The objective is to understand, design, and implement the internal architecture of modern Agentic AI systems before relying on high-level frameworks such as LangChain, LangGraph, CrewAI, or AutoGen.

Every capability is implemented incrementally following production software engineering principles.

---

# Vision

Genesis Agent is designed to demonstrate the skills expected from:

- Senior AI Engineer
- AI Solutions Engineer
- Forward Deployed Engineer (FDE)
- Agentic AI Engineer
- AI Solutions Architect

Instead of tutorial-based development, this project focuses on:

- Software Architecture
- AI Engineering
- Agentic AI
- Design Patterns
- Production Readiness
- Enterprise AI Integration

---

# Engineering Principles

Every sprint follows the same engineering lifecycle:

1. Problem Statement
2. Production Architecture Discussion
3. WHY before HOW
4. Build from First Principles
5. Implementation
6. Code Review
7. Refactoring
8. Git Commit
9. README Update
10. Engineering Journal
11. Interview Questions
12. Industry Mapping

---

# Current Architecture

Genesis currently follows a Planner–Runtime–Tool architecture.

```text
                         USER
                           │
                           ▼
                  ┌─────────────────┐
                  │  Conversation   │
                  │    Manager      │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │     Planner     │
                  │    Qwen3:4B     │
                  └────────┬────────┘
                           │
                           ▼
                  Structured Plan
                           │
                           ▼
                  ┌─────────────────┐
                  │      Plan       │
                  │                 │
                  │ task            │
                  │ parameter       │
                  │ depends_on      │
                  │ result          │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │  Agent Runtime  │
                  │                 │
                  │ Dependency      │
                  │ Resolution      │
                  │ Parameter Flow  │
                  │ Result Storage  │
                  └────────┬────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │   Tool Manager  │
                  └────────┬────────┘
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
            Time       Calculator   File System
                                         │
                              ┌──────────┼──────────┐
                              ▼          ▼          ▼
                            List       Read       Count
                              │
                              ▼
                       Tool Execution
                           Results
                              │
                              ▼
                     LLM Final Synthesis
                              │
                              ▼
                            USER