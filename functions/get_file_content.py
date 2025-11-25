import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    joined_path = os.path.join(working_directory, file_path)
    wd_abs_path = os.path.abspath(working_directory)
    joined_abs_path = os.path.abspath(joined_path)

    if not joined_abs_path.startswith(wd_abs_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(joined_abs_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(joined_abs_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
    except Exception as e:
        return f"Error: {e}"

    if len(file_content_string) == MAX_CHARS:
        file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    return file_content_string
