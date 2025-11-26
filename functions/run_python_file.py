import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):

    joined_path = os.path.join(working_directory, file_path)
    wd_abs_path = os.path.abspath(working_directory)
    joined_abs_path = os.path.abspath(joined_path)

    if not joined_abs_path.startswith(wd_abs_path):
       return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(joined_abs_path):
        return f'Error: File "{file_path}" not found.'

    if not joined_abs_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        proc_run = subprocess.run(['python3', file_path]+args, timeout=30, capture_output=True, cwd=working_directory)
        std_out = proc_run.stdout
        std_err = proc_run.stderr
        decoded_out = std_out.decode('utf-8')
        decoded_err = std_err.decode('utf-8')

        ret_str = f'STDOUT: {decoded_out} STDERR: {decoded_err}'
        if decoded_out == '' and decoded_err == '':
            return f'No output produced.'
        else:
            if proc_run.returncode != 0:
                return f'{ret_str} Process exited with code {proc_run.returncode}'
            else:
                return ret_str
    except Exception as e:
        return f"Error: executing Python file: {e}"
