Genesis Agent --- Engineering Journal

Sprint 5: Dynamic Planning & Agent Runtime

Status: COMPLETEModel: Qwen3 4B via OllamaFocus: Dynamic planning, structured execution, dependencyresolution, parameter propagation, runtime execution, and resilience

1. Sprint Objective

Sprint 5 transformed Genesis from a tool-enabled conversationalapplication into a dynamic planning and execution system.

The goal was to understand and implement the core mechanics behind aplanner-based Agentic AI runtime before introducing higher-levelframeworks.

The key architectural question was:

How does an AI system move from a natural-language request to areliable sequence of tool executions and finally produce an answer?

2. Final Architecture

User
  ↓
ConversationManager
  ↓
Planner (Qwen3:4B)
  ↓
Structured Execution Plan
  ↓
Plan / Execution State
  ↓
Agent Runtime
  ↓
Tool Manager
  ↓
Tools
  ↓
Execution Results
  ↓
LLM Synthesis
  ↓
User

The Runtime is responsible for executing the plan, resolvingdependencies, passing parameters, storing results, and coordinating thefinal response.

3. Major Capabilities Implemented

Dynamic Planning

The Planner dynamically converts a user request into an execution plan.

Example:

How many files are in the current folder?

Plan:

Step 1 → list files
Step 2 → count files
Step 2 depends on Step 1

Structured Planning

The Planner returns structured JSON containing:

step

task

parameter

depends_on

Execution results are maintained by the runtime.

Parameter Propagation

For:

Calculate 50 * 60

the plan contains:

task = calculate
parameter = "50 * 60"

The Runtime passes that parameter to the Calculator tool.

This established the distinction between tool selection and toolinvocation with the correct input.

Dependency Resolution

For:

How many files are in the current folder?

Step 2 depends on Step 1.

The Runtime resolves:

depends_on = 1

and passes the result of Step 1 into Step 2.

Multiple Tool Execution

Genesis was tested with requests containing multiple operations,including reading a file and performing a calculation in the samerequest.

The Planner generated multiple executable steps and the Runtime executedthem successfully.

Tool-less Requests

For:

Tell me a joke

the Planner generated:

{
  "steps": []
}

The Runtime executed no tools and allowed the LLM to answer directly.

4. Problems Encountered and Lessons

Hardcoded Planning

Initially, planning contained hardcoded steps such as:

Get file list
Count files
Return answer

This was useful for understanding execution but was not truly dynamic.

The Planner was then changed to generate plans dynamically.

Planner JSON Failures

The local model sometimes returned invalid JSON, extra text, Pythoncode, or unrelated content.

This led to the implementation of JSON extraction and plan validation.

Lesson: LLM output must be treated as untrusted input and validatedbefore execution.

Model Quality

The initial Phi model produced inconsistent planning behavior.

Qwen3 4B produced more reliable structured plans for this workload.

Lesson: Agent reliability depends on both application architectureand model capability.

Tool Vocabulary Mismatch

The Planner generated:

list files

while an earlier parser expected:

get file list

The Planner was correct, but the application contract was inconsistent.

Lesson: Agent components require stable interfaces and capabilitynames.

Missing Parameters

The Planner correctly selected calculate, but the Runtime initiallypassed None.

The solution was to add a parameter field to the plan and distinguish:

Planner-provided parameters

Previous-step results used as parameters

Tool Exceptions

Invalid mathematical expressions initially produced Python tracebacks.

The Calculator was hardened so invalid expressions became controlledfailures.

Missing files were also changed to return user-friendly errors.

5. Key Architectural Lessons

Planner ≠ Runtime

The Planner decides:

What needs to happen?

The Runtime decides:

How do I execute the plan reliably?

Tool Selection ≠ Tool Execution

Selecting:

calculate

is not enough.

The system also needs:

50 * 60

as the tool input.

Dependencies Represent Data Flow

In:

list files
    ↓
count files

the output of Step 1 becomes the input to Step 2.

Therefore depends_on represents both execution ordering and data flow.

LLM Output Must Be Validated

The final architecture establishes:

LLM
 ↓
Structured Output
 ↓
Validation
 ↓
Deterministic Runtime
 ↓
Tool Execution

The LLM does not directly control arbitrary application execution.

Not Every Request Requires a Tool

An empty plan is valid:

{
  "steps": []
}

An agent should not force tool use when no available capability isrequired.

6. What I Should Be Able to Explain After Sprint 5

What a Planner does.

What an Agent Runtime does.

Why the Planner should not directly execute tools.

Why structured output is required.

How plan validation protects the runtime.

How depends_on works.

How parameters are passed.

How results flow between steps.

Why tool names need stable contracts.

How tool failures are handled.

Why model quality affects planning reliability.

Why an empty plan can be valid.

Where LangGraph could eventually fit.

Where MCP could eventually fit.

7. Industry Mapping

Genesis               Production Concept

Planner               Agent planning/orchestrationPlan                  Execution state / workflow representationConversationManager   Agent orchestratorTool Registry         Capability/tool catalogTool Manager          Tool execution layerdepends_on          Workflow dependencyResult propagation    State/data propagationStructured JSON       LLM/runtime contractMemory                Conversation stateQwen3                 Model providerError handling        Runtime resilience boundary

8. Production Improvements Identified

The current implementation is intentionally first-principles andeducational.

A production implementation would additionally require:

Stronger schema validation

Typed tool contracts

Timeouts

Retries

Structured error objects

Tool authorization

Observability and tracing

Evaluation datasets

Prompt/version management

Model fallback strategies

Persistent execution state

Human approval for sensitive actions

Sandboxed tool execution

Security controls

These are future engineering layers, not Sprint 5 requirements.

9. Final Reflection

The biggest lesson from Sprint 5 was:

An Agent is not simply an LLM plus tools.

A better mental model is:

LLM
 ↓
Planning
 ↓
Structured State
 ↓
Deterministic Runtime
 ↓
Tools
 ↓
Results
 ↓
Synthesis

The LLM provides reasoning and planning capabilities, while the runtimeprovides deterministic control.

This separation establishes the foundation for later capabilities suchas reflection, persistent memory, RAG, MCP, multi-agent collaboration,evaluation, and production deployment.

Sprint 5: COMPLETE