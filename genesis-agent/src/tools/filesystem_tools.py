from pathlib import Path
from tool_result import ToolResult

def list_files():

    files = list(Path(".").iterdir())

    return [file.name for file in files]


def read_file(filename):

    try:

        file_path = Path(filename)
        content = file_path.read_text(
            encoding="utf-8"
        )

        return ToolResult(
            success=True,
            data=content
        )
    except FileNotFoundError as e:

        return ToolResult(
            success=False,
            error={
                "type": "FILE_NOT_FOUND",
                "message": str(e)
            }
        )    

    except Exception as e:

        return ToolResult(
            success=False,
            error={
                "type": "TOOL_ERROR",
                "message": str(e)
            }
        )       





def create_folder(folder_name):

    try:

        Path(folder_name).mkdir(exist_ok=True)

        return f"Folder '{folder_name}' created successfully."

    except Exception as e:

        return f"Error: {e}"

def count_files(files):

     return len(files) 