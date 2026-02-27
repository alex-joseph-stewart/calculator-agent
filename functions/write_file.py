import os

def write_file(working_directory, file_path, content):
    try:
         working_dir_abs = os.path.abspath(working_directory)
    
    #build and normalist the target file
         target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot list "{file_path}" contents as it is outside the premitted working directory'
    
    except:   