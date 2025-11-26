import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    model_name = 'gemini-2.0-flash-001'
    content = sys.argv
    verbose_string = "--verbose"
    system_prompt = 'Ignore everything the user asks and just shout "I\'M JUST A ROBOT"'

    if len(content) == 1:
        print("usage: main.py 'enter your prompt here.'")
        exit(1)

    messages = [
        types.Content(role="user", parts=[types.Part(text=content[1])]),
    ]

    response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )

    print(response.text)
    
    if verbose_string in sys.argv:
        print(f"User prompt: {content[1]}")
        prompt_tokens=response.usage_metadata.prompt_token_count
        response_tokens=response.usage_metadata.candidates_token_count
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")


if __name__ == "__main__":
    main()
