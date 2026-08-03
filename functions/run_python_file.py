import os
import subprocess
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
     try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
#### Will be True or False
        valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args:
            command.extend(args)

        comp_process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output_string_list = []
        if comp_process.returncode != 0:
            output_string_list.append(f'Process exited with code {comp_process.returncode}')
        if comp_process.stdout=="" and comp_process.stderr == "":
            output_string_list.append(f'No output produced')
        if comp_process.stdout!="":
            output_string_list.append(f'STDOUT: {comp_process.stdout}')
        if comp_process.stderr!="":
            output_string_list.append(f'STDERR: {comp_process.stderr}')
        return "\n".join(output_string_list)
     except Exception as e:
         return f'Error: executing Python file: {e}'

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes or Runs a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}
