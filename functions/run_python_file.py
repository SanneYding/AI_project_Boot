import os
import subprocess

def run_python_file(working_directory, file_path, args = []):
    try:
        #normalize paths
        working_directory = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(working_directory, file_path))

        #Security check: Ensure the file is within the working directory
        if not full_path.startswith(working_directory):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'


        #Check if file exists
        if not os.path.isfile(full_path):
            return f'Error: File "{file_path}" not found.'

        
        #Must be a .py file
        if not full_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'

        #prepare command
        command = ['python3', full_path] + args

        #Run the process
        result = subprocess.run(command,
            cwd=working_directory,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=30  #seconds
        )

        #format output
        output_parts = []
        if result.stdout:
            output_parts.append(f'STDOUT:\n{result.stdout}')
        if result.stderr:
            output_parts.append(f'STDERR:\n{result.stderr}')
        if result.returncode != 0:
            output_parts.append(f'Process exited with code {result.returncode}')
        if not output_parts:
            output_parts.append('No output.')
        return '\n'.join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"
        