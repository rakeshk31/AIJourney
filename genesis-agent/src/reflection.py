from tool_result import ToolResult

class Reflection:

    def evaluate(self, execution_results):

        if not execution_results:
            return {
                "status": "success",
                "reason": "No tool execution was required."
            }

        for execution in execution_results:

            result = execution.get("result")

            if result is None:
                continue

            # ToolResult contract
            if hasattr(result, "success"):

                if not result.success:

                    return {
                        "status": "failure",
                        "reason": result.error
                    }

        return {
            "status": "success",
            "reason": "All tool executions completed successfully."
        }