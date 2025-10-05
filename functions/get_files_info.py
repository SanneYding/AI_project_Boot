import os
from google.genai import types  # <-- required for schema declaration

def get_files_info(working_directory, directory="."):
    try:
        # Resolve paths
        wd_abs = os.path.abspath(working_directory)
        full_path = os.path.join(working_directory, directory)
        target_abs = os.path.abspath(full_path)

        # Guardrail: ensure target_abs is within wd_abs
        try:
            if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
                return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        except Exception:
            if not target_abs.startswith(wd_abs.rstrip(os.sep) + os.sep) and target_abs != wd_abs:
                return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_abs):
            return f'Error: "{directory}" is not a directory'

        try:
            entries = sorted(os.listdir(target_abs))
        except Exception as e:
            return f"Error: {e}"

        lines = []
        for name in entries:
            entry_path = os.path.join(target_abs, name)
            try:
                is_dir = os.path.isdir(entry_path)
                size = os.path.getsize(entry_path)
                lines.append(f"- {name}: file_size={size} bytes, is_dir={str(is_dir)}")
            except Exception as e:
                return f"Error: {e}"

        return "\n".join(lines)

    except Exception as e:
        return f"Error: {e}"

# ✅ Schema for LLM tool use
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
