import os

def write_file(working_directory, file_path, content):
    joined_path = os.path.join(working_directory, file_path)
    wd_abs_path = os.path.abspath(working_directory)
    joined_abs_path = os.path.abspath(joined_path)
    fp_dir = os.path.dirname(joined_path)

    if not joined_abs_path.startswith(wd_abs_path):
        return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'

    if fp_dir and not os.path.exists(fp_dir):
        try:
            os.makedirs(fp_dir)
        except Exception as e:
            return f'Error: {e}'

    try:
        with open(joined_abs_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

