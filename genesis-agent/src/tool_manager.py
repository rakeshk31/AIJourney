from tools.datetime_tools import get_current_time
from tools.calculator_tools import calculate_expression
from tools.filesystem_tools import (
    list_files,
    read_file,
    create_folder
)

class ToolManager:

    def execute(self, user_message):

        message = user_message.lower()

        if "time" in message:
            return get_current_time()
        
        if "calculate" in message:

            expression = message.replace("calculate", "").strip()

            return calculate_expression(expression)
        if "list files" in message:
            return list_files()
        if "read" in message:

            filename = message.replace("read", "").strip()

            return read_file(filename)


        if "create folder" in message:

            folder_name = message.replace("create folder", "").strip()

            return create_folder(folder_name)

        return None