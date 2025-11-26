import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.schema_functions import *

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    model_name = 'gemini-2.0-flash-001'
    content = sys.argv
    verbose_string = "--verbose"
    system_prompt = system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

    if len(content) == 1:
        print("usage: main.py 'enter your prompt here.'")
        exit(1)

    messages = [
        types.Content(role="user", parts=[types.Part(text=content[1])]),
    ]

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
    )

    function_call_part = response.function_calls

    if function_call_part != None:
        for func in function_call_part:
            print(f"Calling function: {func.name}({func.args})")
    else:
        print(response.text)
    
    if verbose_string in sys.argv:
        print(f"User prompt: {content[1]}")
        prompt_tokens=response.usage_metadata.prompt_token_count
        response_tokens=response.usage_metadata.candidates_token_count
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")


if __name__ == "__main__":
    main()
