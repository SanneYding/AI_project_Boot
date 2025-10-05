import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types
from functions.schemas import (
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file
)
from functions.call_function import call_function

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    print("Hello from ai-project!")
    model = "gemini-2.0-flash-001"

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    # Create the tool list
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )

    is_verbose = "--verbose" in sys.argv
    if is_verbose:
        sys.argv.remove("--verbose")

    if len(sys.argv) < 2:
        print("Usage: python main.py <prompt>")
        sys.exit(1)

    prompt = " ".join(sys.argv[1:])
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    for _ in range(20):  # max 20 iterations
        try:
            response = client.models.generate_content(
                model=model,
                contents=messages,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    tools=[available_functions]
                )
            )

            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)

                    # Handle any function call
                    for part in candidate.content.parts:
                        if part.function_call:
                            if is_verbose:
                                print(f"Calling function: {part.function_call.name}({part.function_call.args})")
                            else:
                                print(f" - Calling function: {part.function_call.name}")

                            function_response = call_function(part.function_call, verbose=is_verbose)
                            messages.append(function_response)

                            if is_verbose and function_response.parts:
                                print("->", function_response.parts[0].function_response.response)
                            break
                    else:
                        # No function call, just text response
                        if candidate.content.parts:
                            print("Final response:")
                            print(candidate.content.parts[0].text)
                        return
        except Exception as e:
            print(f"Error during execution: {e}")
            return

    print("Max iterations reached without a final response.")

if __name__ == "__main__":
    main()
