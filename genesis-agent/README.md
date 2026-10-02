# Genesis Agent

An agentic AI engineering project built incrementally to explore and implement the core components of an AI agent runtime, from local LLM interaction to planning, tool execution, memory, retrieval-augmented generation (RAG), semantic search, and Model Context Protocol (MCP) integration.

The project emphasizes production-oriented engineering practices, modular architecture, deterministic execution, separation of concerns, and understanding the trade-offs behind agentic AI design decisions.

## Project Objectives

- Understand agent architecture by building from first principles.
- Separate LLM-based reasoning from deterministic application logic.
- Implement planning, tool execution, memory, and knowledge retrieval as modular components.
- Explore interoperability between AI applications and external tools using MCP.
- Build a portfolio project that demonstrates agent engineering and AI solution design skills.

## Current Capabilities

Genesis Agent has been developed incrementally through the following milestones:

- **Local LLM integration:** Generate responses using a locally hosted model through Ollama.
- **Conversation memory:** Maintain conversational context during an interaction.
- **Tool calling:** Execute application capabilities through a controlled tool interface.
- **Tool registry and management:** Register available tools and route execution through a central manager.
- **Dynamic planning:** Generate structured task plans using the LLM.
- **Execution and reflection:** Track tool execution results and evaluate task completion.
- **Persistent memory:** Store conversation information using SQLite.
- **RAG:** Retrieve relevant information from a local knowledge source.
- **Semantic search:** Use embeddings-based retrieval to identify semantically relevant content.
- **MCP integration:** Discover tools exposed by an MCP server and invoke them through the agent's tool execution layer.

## Architecture

The architecture separates reasoning, orchestration, capability discovery, and execution.

| Component | Responsibility |
|---|---|
| Ollama | Runs the local language model. |
| Planner | Produces a structured plan from the user's request. |
| Conversation Manager | Orchestrates the agent workflow and manages conversation state. |
| Memory | Maintains active conversational context. |
| MemoryStore | Persists conversation information in SQLite. |
| Tool Registry | Exposes the capabilities available to the agent, including discovered MCP tools. |
| Tool Manager | Routes requests to local tools or the MCP client. |
| Command Parser | Maps planned tasks to recognized tool commands. |
| RAG / Semantic Retrieval | Retrieves relevant information from the knowledge source. |
| MCP Client | Connects to an MCP server, discovers tools, and invokes them. |
| MCP Server | Exposes tools to MCP-compatible clients. |

## Sprint 10: Model Context Protocol (MCP) Integration

### Objective

Integrate the Model Context Protocol (MCP) into Genesis Agent so that the agent can discover and execute tools exposed by an MCP server, rather than relying exclusively on locally defined tools.

### Why MCP?

Without a standard protocol, each AI application may require custom integration code for each external tool or service. MCP provides a standard client-server interface through which compatible applications can discover and invoke tools.

In Genesis Agent, MCP is an additional integration mechanism. It complements the existing local tool registry and execution architecture.

### Implementation

The Sprint 10 implementation includes:

- An MCP server built with the Python MCP SDK and FastMCP.
- A sample `greet` tool exposed by the MCP server.
- An MCP client that initializes a session, discovers available tools, and invokes a tool.
- Tool discovery integrated into the Genesis Agent tool registry.
- Tool routing in `ToolManager` for commands using the `mcp:` prefix.
- Command parsing support for MCP tool names.

### MCP Execution Flow

1. The planner produces a task that identifies an MCP tool, such as `mcp:greet`.
2. The command parser recognizes the MCP-prefixed tool name.
3. The tool manager identifies the command as an MCP invocation.
4. The MCP client launches/connects to the configured server using standard input/output (stdio) transport.
5. The client initializes the MCP session and invokes the requested tool.
6. The tool result is returned to the agent's execution flow.

### Current Example Tool

The MCP server exposes a sample tool:

- **Tool name:** `greet`
- **Input:** A person's name.
- **Output:** A greeting message.

Example expected output:

`Hello, Rakesh! Greetings from the Genesis MCP server.`

### Design Decisions

- **Local and remote capability separation:** Existing local tools remain available; MCP tools are routed separately.
- **Standardized integration:** MCP is used for tool discovery and invocation instead of implementing a custom protocol.
- **Incremental adoption:** A small greeting tool validates the integration before adding more useful tools.
- **Controlled execution:** The LLM identifies the task, while application code handles tool routing and invocation.

### Current Limitations

- The current example MCP server exposes a greeting tool and is intended as a proof of integration.
- The current MCP routing implementation maps the supplied parameter to a `name` argument. It is therefore not yet a generic argument mapper for arbitrary MCP tool schemas.
- The current client creates a new server process and session for discovery or invocation. A persistent session lifecycle could reduce repeated startup overhead.
- Tool execution and reflection must be validated against actual execution results so that a failed or unparsed step is not reported as successful.

## Prerequisites

- Python installed.
- Ollama installed and running.
- The local language model configured for the project.
- Project dependencies installed in the Python virtual environment.

## Setup

Run these commands from the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Ensure Ollama is running and the model configured in the project is available before running the full agent.

## Run the MCP Example

With the virtual environment activated:

```powershell
python src/mcp_client.py
```

The example should list the discovered MCP tools and invoke the `greet` tool.

To run the MCP server directly:

```powershell
python src/mcp_server.py
```

The server uses stdio transport, so it waits for an MCP client rather than behaving like a conventional HTTP web server. To test the client, run the client command above in a separate terminal; do not expect the standalone server command to print a greeting by itself.

## Testing

Run the project's test suite:

```powershell
python -m pytest -q
```

Also validate the following manually:

1. The MCP client discovers the `greet` tool.
2. The MCP client successfully invokes `greet`.
3. Genesis Agent can execute a request that uses `mcp:greet`.
4. Existing local tools continue to work after MCP integration.
5. Failed or unrecognized tool executions are not reported as successful.

Document the actual test results before marking Sprint 10 complete.

## Future Improvements

- Support generic MCP tool arguments using each tool's input schema.
- Improve MCP session lifecycle and connection reuse.
- Add additional MCP servers and useful tools.
- Improve execution tracing, error handling, and reflection validation.
- Add automated tests for MCP discovery, invocation, and agent-level integration.

## Development Approach

Genesis Agent is developed through incremental sprints. Each sprint focuses on understanding the problem, discussing architecture and trade-offs, implementing the feature, reviewing and refactoring the code, testing, updating documentation, and committing the completed work.
