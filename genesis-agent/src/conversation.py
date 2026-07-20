from memory import Memory
from agent import chat


class ConversationManager:

    def __init__(self):
        self.memory = Memory()

    def ask(self, user_message):

        self.memory.add_user_message(user_message)

        messages = self.memory.get_history()

        response = chat(messages)

        self.memory.add_assistant_message(response)

        return response