import os

# Set the path to the main directory containing subfolders
main_directory = "."

# Iterate over all the subdirectories
for subfolder in os.listdir(main_directory):
    subfolder_path = os.path.join(main_directory, subfolder)
    
    # Check if the current item is a directory
    if os.path.isdir(subfolder_path):
        # Find the .usd file in the subfolder
        for file in os.listdir(subfolder_path):
            if file.endswith(".usd"):
                # Construct the old and new file paths
                old_file_path = os.path.join(subfolder_path, file)
                new_file_path = os.path.join(subfolder_path, f"{subfolder}.usd")
                
                # Rename the file to match the subfolder name
                os.rename(old_file_path, new_file_path)
                print(f"Renamed: {old_file_path} -> {new_file_path}")
                break  # Exit after renaming the first .usd file (if there's more than one)
