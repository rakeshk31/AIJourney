import json

from agent import chat
from plan import Plan
from tool_registry import get_capabilities


class Planner:

    def create_plan(self, user_message):

        capabilities = get_capabilities()

        capability_names = [
            capability["name"]
            for capability in capabilities
        ]

        capability_text = "\n".join(
            f"- {capability['name']}: "
            f"{capability['description']}"
            for capability in capabilities
        )

        # Build the JSON schema dynamically
        # from the Tool Registry
        plan_schema = {
            "type": "object",
            "properties": {
                "steps": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "step": {
                                "type": "integer"
                            },
                            "task": {
                                "type": "string",
                                "enum": capability_names
                            },
                            "parameter": {
                                "type": [
                                    "string",
                                    "null"
                                ]
                            },
                            "depends_on": {
                                "type": [
                                    "integer",
                                    "null"
                                ]
                            }
                        },
                        "required": [
                            "step",
                            "task",
                            "depends_on"
                        ]
                    }
                }
            },
            "required": [
                "steps"
            ]
        }

        prompt = f"""
You are an AI agent planner.

User request:

{user_message}

Available tools:

{capability_text}

Create the minimum execution plan required
to satisfy the user's request.

Rules:

1. Use only the available tools.

2. The task must exactly match an available
   tool name.

3. If a tool requires input, put that input
   in the parameter field.

4. If the input comes from a previous step,
   set parameter to null and use depends_on.

5. If one tool can directly satisfy the request,
   create only one step.

6. Do not use unrelated tools.

7. For questions about information contained
   in the knowledge base, use the
   "search knowledge" tool when available.

8. For "search knowledge", the user's question
   itself should be placed in the parameter field.

9. Do not answer the user.

10. Do not write Python code.

11. Return only the execution plan.

Example 1:

{{
    "steps": [
        {{
            "step": 1,
            "task": "time",
            "parameter": null,
            "depends_on": null
        }}
    ]
}}

Example 2:

For "Calculate 50 * 60":

{{
    "steps": [
        {{
            "step": 1,
            "task": "calculate",
            "parameter": "50 * 60",
            "depends_on": null
        }}
    ]
}}

Example 3:

For "How many files are in the current folder?":

{{
    "steps": [
        {{
            "step": 1,
            "task": "list files",
            "parameter": null,
            "depends_on": null
        }},
        {{
            "step": 2,
            "task": "count files",
            "parameter": null,
            "depends_on": 1
        }}
    ]
}}

Example 4:

For "What database does Genesis use
for persistent memory?":

{{
    "steps": [
        {{
            "step": 1,
            "task": "search knowledge",
            "parameter": "What database does Genesis use for persistent memory?",
            "depends_on": null
        }}
    ]
}}
"""

        response = chat(
            [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format=plan_schema
        )

        print("\n===== PLANNER RAW RESPONSE =====")
        print(response)
        print("================================")

        plan_data = json.loads(response)

        self._validate_plan(
            plan_data,
            capability_names
        )

        plan = Plan()

        for step in plan_data["steps"]:

            plan.add_step({
                "step": step["step"],
                "task": step["task"],
                "parameter": step["parameter"],
                "result": None,
                "depends_on": step["depends_on"]
            })

        return plan

    def _validate_plan(
        self,
        plan_data,
        capability_names
    ):

        if "steps" not in plan_data:
            raise ValueError(
                "Planner response does not contain 'steps'."
            )

        if not isinstance(
            plan_data["steps"],
            list
        ):
            raise ValueError(
                "'steps' must be a list."
            )

        for step in plan_data["steps"]:

            if step["task"] not in capability_names:

                raise ValueError(
                    "Planner generated invalid "
                    f"capability: {step['task']}"
                )

            if step["depends_on"] is not None:

                if step["depends_on"] >= step["step"]:

                    raise ValueError(
                        f"Step {step['step']} cannot "
                        f"depend on step "
                        f"{step['depends_on']}."
                    )