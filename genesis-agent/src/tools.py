from datetime import datetime
import os

def get_current_time():

    current_time = datetime.now()

    return current_time.strftime("%I:%M:%S %p")

def calculate_expression(expression):

    result = eval(expression)

    return str(result)
def list_files():

    files = os.listdir()

    return "\n".join(files)
def read_file(filename):

    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()

    except Exception as e:
        return f"Error: {e}"


def create_folder(folder_name):

    try:
        os.makedirs(folder_name, exist_ok=True)
        return f"Folder '{folder_name}' created successfully."

    except Exception as e:
        return f"Error: {e}"