DEBUG = False

from memory import Memory
from agent import chat
from tool_manager import ToolManager
from planner import Planner
from command_parser import CommandParser


class ConversationManager:

    def __init__(self):

        self.planner = Planner()
        self.memory = Memory()
        self.tool_manager = ToolManager()
        self.command_parser = CommandParser()

    def ask(self, user_message):

        # -------------------------------------------------
        # 1. Store user message
        # -------------------------------------------------

        self.memory.add_user_message(user_message)

        # -------------------------------------------------
        # 2. Create dynamic execution plan
        # -------------------------------------------------

        plan = self.planner.create_plan(user_message)

        print("\n===== PLAN =====")

        for step in plan.get_steps():
            print(step)

        print("=================\n")

        # -------------------------------------------------
        # 3. Execute each planned step
        # -------------------------------------------------

        for step in plan.get_steps():

            step_number = step["step"]
            task = step["task"]
            dependency_step = step["depends_on"]

            print(
                f"\nExecuting Step {step_number}: {task}"
            )

            # ---------------------------------------------
            # Parse task into executable command
            # ---------------------------------------------

            parsed_command = self.command_parser.parse_task(
                task
            )

            if parsed_command is None:

                print(
                    f"Could not parse task: {task}"
                )

                continue

            # ---------------------------------------------
            # Determine tool parameter
            #
            # Two possibilities:
            #
            # 1. Independent step
            #    → use parameter from Planner
            #
            # 2. Dependent step
            #    → use result from previous step
            # ---------------------------------------------

            if dependency_step is not None:

                dependency_result = (
                    self._get_step_result(
                        plan,
                        dependency_step
                    )
                )

                print(
                    f"Dependency Step "
                    f"{dependency_step} result: "
                    f"{dependency_result}"
                )

                if dependency_result is None:

                    print(
                        f"Cannot execute Step "
                        f"{step_number}: dependency "
                        f"Step {dependency_step} "
                        f"has no result."
                    )

                    continue

                parsed_command["parameter"] = (
                    dependency_result
                )

            else:

                # Parameter supplied directly by Planner
                parsed_command["parameter"] = (
                    step.get("parameter")
                )

            # ---------------------------------------------
            # Execute tool
            # ---------------------------------------------

            print(
                f"Command sent to ToolManager: "
                f"{parsed_command}"
            )

            tool_response = self.tool_manager.execute(
                parsed_command
            )

            # ---------------------------------------------
            # Store tool result in Plan
            # ---------------------------------------------

            if tool_response is not None:

                plan.update_step_result(
                    step_number,
                    tool_response
                )

                # Store tool execution in memory
                self.memory.add_assistant_message(
                    f"Step {step_number} result: "
                    f"{tool_response}",
                    source="tool"
                )

                print(
                    f"Step {step_number} result: "
                    f"{tool_response}"
                )

        # -------------------------------------------------
        # 4. Collect successful execution results
        # -------------------------------------------------

        execution_results = []

        for step in plan.get_steps():

            if step["result"] is not None:

                execution_results.append(
                    f"Step {step['step']}: "
                    f"{step['result']}"
                )

        # -------------------------------------------------
        # 5. Ask LLM to synthesize final answer
        # -------------------------------------------------

        synthesis_message = f"""
Use the following tool execution results to answer
the user's original question.

Execution results:

{execution_results}

Provide a concise and direct answer to the user.
"""

        history = self.memory.get_history(
            limit=10
        )

        history.append(
            {
                "role": "user",
                "content": synthesis_message
            }
        )

        response = chat(history)

        # -------------------------------------------------
        # 6. Store final answer
        # -------------------------------------------------

        self.memory.add_assistant_message(
            response,
            source="llm"
        )

        return response

    # =====================================================
    # Helper: Get result from a previous plan step
    # =====================================================

    def _get_step_result(self, plan, step_number):

        for step in plan.get_steps():

            if step["step"] == step_number:
                return step["result"]

        return None