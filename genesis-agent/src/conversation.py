DEBUG = False

from memory import Memory
from agent import chat
from tool_manager import ToolManager
from planner import Planner
from command_parser import CommandParser
from reflection import Reflection


class ConversationManager:

    def __init__(self):

        self.planner = Planner()
        self.memory = Memory()
        self.tool_manager = ToolManager()
        self.command_parser = CommandParser()
        self.reflection = Reflection()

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
        # 3. Execute plan
        # -------------------------------------------------

        for step in plan.get_steps():

            print(
                f"\nExecuting Step {step['step']}: "
                f"{step['task']}"
            )

            # ---------------------------------------------
            # Parse task
            # ---------------------------------------------

            parsed_command = self.command_parser.parse_task(
                step["task"]
            )

            if parsed_command is None:

                print(
                    f"Could not parse task: "
                    f"{step['task']}"
                )

                continue

            # ---------------------------------------------
            # Resolve dependency
            # ---------------------------------------------

            dependency_step = step["depends_on"]

            if dependency_step is not None:

                dependency_result = None

                for previous_step in plan.get_steps():

                    if previous_step["step"] == dependency_step:

                        dependency_result = previous_step["result"]
                        break

                print(
                    f"Dependency Step {dependency_step} "
                    f"result: {dependency_result}"
                )

                parsed_command["parameter"] = dependency_result
            else :
                  parsed_command["parameter"] = step.get("parameter")    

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
            # Store result in Plan
            # ---------------------------------------------

            if tool_response is not None:

                plan.update_step_result(
                    step["step"],
                    tool_response
                )

                self.memory.add_assistant_message(
                    f"Step {step['step']} result: "
                    f"{tool_response}",
                    source="tool"
                )

                print(
                    f"Step {step['step']} result: "
                    f"{tool_response}"
                )

        # -------------------------------------------------
        # 4. Reflection
        # -------------------------------------------------

        reflection_result = self.reflection.evaluate(
            plan.get_steps()
        )

        print("\n===== REFLECTION =====")
        print(reflection_result)
        print("======================\n")

        # -------------------------------------------------
        # 5. Stop if execution failed
        # -------------------------------------------------

        if reflection_result["status"] == "failure":
            reason = reflection_result["reason"]
            if isinstance(reason, dict):
                reason = reason.get(
                    "message",
                    str(reason)
                )
            response = (
                "I could not complete the request. "
                + str(reason)
            )

            self.memory.add_assistant_message(
                response,
                source="reflection"
            )

            return response

        # -------------------------------------------------
        # 6. Collect execution results
        # -------------------------------------------------

        execution_results = []

        for step in plan.get_steps():

            if step["result"] is not None:

                execution_results.append(
                    f"Step {step['step']}: "
                    f"{step['result']}"
                )

        # -------------------------------------------------
        # 7. Ask LLM to synthesize final answer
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
        # 8. Store final answer
        # -------------------------------------------------

        self.memory.add_assistant_message(
            response,
            source="llm"
        )

        return response