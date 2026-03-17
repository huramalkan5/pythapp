import os
import shutil

# Define the path to the folder you want to organize
folder_path = '/path/to/your/downloads/folder' # Replace with your actual path

# Ensure the path exists
if not os.path.exists(folder_path):
    print(f"Error: Folder not found at {folder_path}")
    sys.exit(1)

# Iterate over all files in the directory
for filename in os.listdir(folder_path):
    # Skip directories
    if os.path.isdir(os.path.join(folder_path, filename)):
        continue

    # Get the file extension and remove the dot
    _, extension = os.path.splitext(filename)
    extension = extension[1:].lower() # e.g., 'jpg', 'pdf'

    # If no extension (like a file named 'config'), put it in an 'Other' folder
    if not extension:
        extension = 'other'

    # Create a new directory for the file type if it doesn't exist
    category_folder = os.path.join(folder_path, extension.capitalize() + "_Files")
    if not os.path.exists(category_folder):
        os.makedirs(category_folder)

    # Move the file to the category folder
    source_path = os.path.join(folder_path, filename)
    destination_path = os.path.join(category_folder, filename)
    shutil.move(source_path, destination_path)
    print(f"Moved: {filename} to {category_folder}")
