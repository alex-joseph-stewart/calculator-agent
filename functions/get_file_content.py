import os

def get_file_content(working_directory, file_path):
    try:
    #resolve the absolute working directory
        working_dir_abs = os.path.abspath(working_directory)
    
    #build and normalist the target file
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot list "{file_path}" contents as it is outside the premitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        else:
            content = f"Result for '{file_path}' file:\n"

        with open(target_file, "r") as f:    
            
            MAX_CHARS = 1000

            file_content_string = f.read(MAX_CHARS)

            content += file_content_string

            if f.read(1):
                # After reading the first MAX_CHARS...
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {e}"


get_file_content('calculator', 'main.py')