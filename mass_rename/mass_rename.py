import os
import shutil


# Files that cannot be read will be copied and simply renamed
UNREADABLE_FILE_EXTENSIONS = [".png", ".jpeg", ".jpg"]

MULTIPLE_RUNS = ["acacia", "birch", "cherry", "mangrove", "dark_oak", "jungle", "spruce"]

# Whether to use the MULTIPLE_RUNS list
multiple_runs = True
# The old string to be replaced
contain_string = "oak"
# The new string that will be replacing the old
new_string = ""
# The type of file
file_extension = ".png"
# The directory that contains the files to mass rename
directory_path = r"C:\Users\phu_m\Desktop\Coding\MC Modding\Cozy Camps\Cozy Camps\src\main\resources\assets\cozycamps\textures\buffer"

print()
if multiple_runs:
    for i, temp_new_string in enumerate(MULTIPLE_RUNS):
        new_string = temp_new_string
        for filename in os.listdir(directory_path):    
            if UNREADABLE_FILE_EXTENSIONS.__contains__(file_extension) and filename.endswith(file_extension) and contain_string in filename:
                old_path = os.path.join(directory_path, filename)
                new_filename = filename.replace(contain_string, new_string)
                new_path = os.path.join(directory_path, new_filename)
                shutil.copyfile(old_path, new_path)
                
                print(f"Copied: {new_path}")
            elif filename.endswith(file_extension) and contain_string in filename:
                old_path = os.path.join(directory_path, filename)
                new_filename = filename.replace(contain_string, new_string)
                new_path = os.path.join(directory_path, new_filename)
                
                with open(old_path, "r") as f:
                    content = f.read()
                
                new_content = content.replace(contain_string, new_string)
                
                with open(new_path, "w") as f:
                    f.write(new_content)
                
                print(f"Renamed: {new_path}")
                
print()
print("Mass Renaming Complete")
print()