import os

def get_files_info(working_directory, directory="."):
    joined_path = os.path.join(working_directory, directory)
    wd_abs_path = os.path.abspath(working_directory)
    joined_abs_path = os.path.abspath(joined_path)

    if not joined_abs_path.startswith(wd_abs_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(joined_abs_path):
        return f'Error: "{directory}" is not a directory'

    try:
        contents = os.listdir(joined_abs_path)
        joined_list = []

        for file in contents:
            full_path = os.path.join(joined_abs_path, file)
            is_it_dir = os.path.isdir(full_path)
            file_size = os.path.getsize(full_path)
            info = f'- {file}: file_size={file_size}, is_dir={is_it_dir}'
            joined_list.append(info)

        return "\n".join(joined_list)
    except Exception as e:
        return f"Error: {e}"
