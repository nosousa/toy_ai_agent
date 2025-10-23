import os, subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    wd_path = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(wd_path, file_path))
    
    if not abs_file_path.startswith(wd_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        command = ["python", abs_file_path] + list(args)
        completed_process = subprocess.run(command, timeout=30, capture_output=True, text=True, cwd=wd_path)
        
        out = []
        if completed_process.stdout:
            out.append(f"STDOUT: {completed_process.stdout}")
        
        if completed_process.stderr:
            out.append(f"STDERR: {completed_process.stderr}")
        
        if completed_process.returncode:
            out.append(f"\nProcess exited with code {completed_process.returncode}.")

        return "\n".join(out) if out else "No output produced."
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments, file path is constrained to the working directory. If there are no arguments, run the file without any",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Additional arguments passed to the Python command. If not specified, no arguments are passed.",
            ),
        },
    ),
)