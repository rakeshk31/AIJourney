from tools.datetime_tools import get_current_time
from tools.calculator_tools import calculate_expression
from tools.filesystem_tools import (
    list_files,
    read_file,
    create_folder,
    count_files
)

TOOLS = {
    "time": {
        "function": get_current_time,
        "requires_parameter": False,
        "description": "Get the current date and time."
    },

    "calculate": {
        "function": calculate_expression,
        "requires_parameter": True,
        "description": "Perform a mathematical calculation."
    },

    "list files": {
        "function": list_files,
        "requires_parameter": False,
        "description": "List files in the current folder."
    },

    "read file": {
        "function": read_file,
        "requires_parameter": True,
        "description": "Read the contents of a specified file."
    },

    "create folder": {
        "function": create_folder,
        "requires_parameter": True,
        "description": "Create a new folder."
    },
    "count files": {
    "function": count_files,
    "requires_parameter": True,
    "description": "Count the files provided as input."
}
}
def get_capabilities():

    capabilities = []

    for name, tool in TOOLS.items():

        capabilities.append({
            "name": name,
            "description": tool["description"],
            "requires_parameter": tool["requires_parameter"]
        })

    return capabilities