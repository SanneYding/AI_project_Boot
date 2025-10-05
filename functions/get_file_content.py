import os
from config import MAX_FILE_CONTENT_LENGTH


def get_file_content(working_directory, file_path):
    try:
        working_directory = os.path.abspath(working_directory)
        full_path = os.path.join(working_directory, file_path)  # per spec

        if not full_path.startswith(working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(full_path, 'r', encoding = 'utf-8', errors = 'replace') as f:
            content = f.read()

        if len(content) > MAX_FILE_CONTENT_LENGTH:
            return content[:MAX_FILE_CONTENT_LENGTH] + \
                f'\n[...File "{file_path}" truncated at {MAX_FILE_CONTENT_LENGTH} characters]'

        return content

    except Exception as e:
        return f"Error: {e}"