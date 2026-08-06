from tools.datetime_tools import get_current_time
from tools.calculator_tools import calculate_expression
from tools.filesystem_tools import (
    list_files,
    read_file,
    create_folder
)

TOOLS = {
    "time": {
        "function": get_current_time,
        "requires_parameter": False
    },

    "calculate": {
        "function": calculate_expression,
        "requires_parameter": True
    },

    "list files": {
        "function": list_files,
        "requires_parameter": False
    },

    "read file": {
        "function": read_file,
        "requires_parameter": True
    },

    "create folder": {
        "function": create_folder,
        "requires_parameter": True
    }
}