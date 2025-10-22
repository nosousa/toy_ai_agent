import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    # directory is a relative path to working dir
    wd_path = os.path.abspath(working_directory)
    dir_path = os.path.abspath(os.path.join(wd_path, directory))
            
    if not dir_path.startswith(wd_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(dir_path):
        return f'Error: "{directory}" is not a directory'
    
    try:
        files_info = []
        for name in os.listdir(dir_path):
            path = os.path.join(dir_path, name)
            size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
            files_info.append(f"- {name}: size={size} bytes, is_dir={is_dir}")

        return "\n".join(files_info)
    
    except Exception as e:
        return f"Error listing files: {e}"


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