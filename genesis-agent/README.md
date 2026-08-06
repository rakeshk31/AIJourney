# Genesis Agent

> A production-style AI Agent built from first principles using Python and a local LLM.

Genesis Agent is my flagship AI Engineering portfolio project, built while pursuing my M.Tech in Artificial Intelligence & Machine Learning.

The objective is **not** to build another chatbot.

The objective is to understand, design, and implement the internal architecture of modern Agentic AI systems before relying on high-level frameworks such as LangChain, LangGraph, CrewAI, or AutoGen.

Every feature is implemented incrementally following production software engineering principles.

---

# Vision

Genesis Agent is designed to demonstrate the skills expected from:

- Senior AI Engineer
- AI Solutions Engineer
- Forward Deployed Engineer (FDE)
- Agentic AI Engineer

Instead of tutorial-based development, this project focuses on:

- Software Architecture
- AI Engineering
- Design Patterns
- Production Readiness
- Enterprise AI Integration

---

# Engineering Principles

Every sprint follows the same engineering lifecycle.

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

```
User
 │
 ▼
main.py
 │
 ▼
ConversationManager
 │
 ▼
CommandParser
 │
 ▼
ToolRegistry
 │
 ▼
ToolManager
 │
 ▼
Tool
 │
 ▼
Ollama (Phi)
```

---

# Current Features

## Local LLM Integration

- Ollama Integration
- Phi Model
- Conversation Interface

---

## Conversation Memory

- Stores conversation history
- Sends context to the LLM
- Maintains multi-turn conversations

---

## Tool Calling

Current built-in tools:

- Current Time
- Calculator
- List Files
- Read File
- Create Folder

---

## Tool Registry

Implemented a registry-based architecture to decouple tool discovery from execution.

Benefits:

- Low Coupling
- High Cohesion
- Easily extensible
- Production-oriented architecture

---

## Command Parser

Responsible for:

- Detecting user intent
- Extracting tool parameters
- Returning structured commands

This separates parsing from execution following the Single Responsibility Principle.

---

# Current Project Structure

```
genesis-agent/

│
├── src/
│   ├── main.py
│   ├── conversation.py
│   ├── memory.py
│   ├── command_parser.py
│   ├── tool_manager.py
│   ├── tool_registry.py
│   │
│   └── tools/
│       ├── __init__.py
│       ├── datetime_tools.py
│       ├── calculator_tools.py
│       └── filesystem_tools.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# Sprint Progress

| Sprint | Feature | Status |
|---------|----------|--------|
| Sprint 1 | Local LLM Integration | ✅ |
| Sprint 2 | Conversation Memory | ✅ |
| Sprint 3.1 | Time Tool | ✅ |
| Sprint 3.2 | Calculator Tool | ✅ |
| Sprint 3.3 | File System Tools | ✅ |
| Sprint 4 | Tool Registry & Command Parser | ✅ |
| Sprint 5 | Planning | ⏳ |
| Sprint 6 | Reflection | ⏳ |
| Sprint 7 | Persistent Memory | ⏳ |
| Sprint 8 | RAG | ⏳ |
| Sprint 9 | Embeddings & Vector Database | ⏳ |
| Sprint 10 | MCP Integration | ⏳ |
| Sprint 11 | Multi-Agent Collaboration | ⏳ |
| Sprint 12 | FastAPI & Docker Deployment | ⏳ |

---

# Engineering Concepts Implemented

- Object-Oriented Programming
- Separation of Concerns
- Single Responsibility Principle (SRP)
- Open/Closed Principle (OCP)
- Low Coupling
- High Cohesion
- Registry Pattern
- Modular Architecture
- Conversation Orchestration

---

# Technology Stack

## AI

- Ollama
- Phi
- Local LLM

## Programming

- Python

## Development

- VS Code
- Git
- GitHub

---

# Upcoming Features

- Planner
- Reflection
- Long-Term Memory
- Retrieval-Augmented Generation (RAG)
- Embeddings
- Vector Database
- MCP (Model Context Protocol)
- Multi-Agent Collaboration
- AI Evaluation
- Observability
- FastAPI
- Docker
- Cloud Deployment

---

# Learning Objectives

This repository demonstrates practical implementation of:

- AI Agent Architecture
- LLM Integration
- Software Engineering
- AI Design Patterns
- Production AI Systems
- Enterprise AI Development

---

# Why This Project?

Most AI tutorials teach **how to use frameworks**.

Genesis Agent focuses on understanding **how those frameworks work internally**.

Every architectural component is implemented from scratch to build strong engineering intuition before adopting higher-level frameworks.

---

# Author

**Rakesh**

Principal Software Engineer

M.Tech – Artificial Intelligence & Machine Learning

Building production-style AI systems one sprint at a time.
