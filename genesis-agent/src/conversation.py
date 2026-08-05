DEBUG = False
from memory import Memory
from agent import chat
from tool_manager import ToolManager

class ConversationManager:

    def __init__(self):
        self.memory = Memory()
        self.tool_manager = ToolManager()

    def ask(self, user_message):

        # Save user message
        self.memory.add_user_message(user_message)

        # Check if a tool can answer
        tool_response = self.tool_manager.execute(user_message)

        if tool_response:

            self.memory.add_assistant_message(tool_response, source="tool")

            return tool_response

        # Otherwise ask LLM
        history = self.memory.get_history(limit=10)
        if DEBUG:
            print("\n===== Conversation History =====")

            for message in history:
                print(f"{message['role']:10} : {message['content']}")

            print("=" * 40)

        response = chat(history)

        self.memory.add_assistant_message(response,source="llm")

        return response