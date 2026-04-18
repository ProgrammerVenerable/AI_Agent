import os
def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_directory = os.path.normpath(os.path.join(working_dir_abs, directory))

    #Checks if the target directory is within the permitted workspace
    if os.path.commonpath([working_dir_abs, target_directory]) != working_dir_abs:
        return f"Error: Cannot list '{directory}' as it is outside the permitted working directory"
    
    if not os.path.isdir(target_directory):
        return f"Error: '{directory}' is not a directory"
    
    try:
        content = f"Result for {directory} directory:\n"
        for item in os.listdir(target_directory):
            item_path = os.path.join(target_directory, item)
            content += (
                f"- {item}: "
                f"file_size={os.path.getsize(item_path)}, "
                f"is_dir={os.path.isdir(item_path)}\n")

        return content.strip("\n")
    except Exception as e:
        return f"Error: {e}"


        
