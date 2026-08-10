from pathlib import Path

def list_files():

    files = list(Path(".").iterdir())

    return [file.name for file in files]


def read_file(filename):

    try:

        file_path = Path(filename)

        return file_path.read_text(encoding="utf-8")

    except Exception as e:

        return f"Error: {e}"


def create_folder(folder_name):

    try:

        Path(folder_name).mkdir(exist_ok=True)

        return f"Folder '{folder_name}' created successfully."

    except Exception as e:

        return f"Error: {e}"

def count_files(files):

     return len(files) 