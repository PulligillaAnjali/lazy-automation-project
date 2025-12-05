import os
import shutil

# ---------------------------------------------------
#  Lazy Automation Project – Desktop File Organizer
# ---------------------------------------------------

def organize_desktop(path):
    # Folder categories with supported file extensions
    folders = {
        "Images": ["jpg", "jpeg", "png", "gif", "svg", "bmp"],
        "Documents": ["pdf", "doc", "docx", "txt", "ppt", "pptx", "xlsx", "csv"],
        "Videos": ["mp4", "mov", "avi", "mkv"],
        "Music": ["mp3", "wav", "aac"],
        "Archives": ["zip", "rar", "tar", "gz"],
        "Code": ["py", "js", "java", "cpp", "html", "css", "ts"],
        "Others": []   # if extension doesn't match above
    }

    # Create folders if not present
    for folder_name in folders:
        folder_path = os.path.join(path, folder_name)
        os.makedirs(folder_path, exist_ok=True)

    # Process all files on the Desktop
    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        # Ignore directories (folders)
        if os.path.isdir(file_path):
            continue

        # Get file extension
        if "." in file:
            extension = file.split(".")[-1].lower()
        else:
            extension = ""  # files without extension

        # Check which folder it belongs to
        moved = False
        for folder_name, ext_list in folders.items():
            if extension in ext_list:
                shutil.move(file_path, os.path.join(path, folder_name, file))
                print(f"Moved {file} → {folder_name}")
                moved = True
                break

        # Move unknown files to "Others"
        if not moved:
            shutil.move(file_path, os.path.join(path, "Others", file))
            print(f"Moved {file} → Others")

# ---------------------------------------------------
#  RUN SCRIPT
# ---------------------------------------------------
if __name__ == "__main__":
    desktop_path = os.path.expanduser("~/Desktop")   # auto-detect Desktop path
    print("Organizing Desktop... Please wait...")
    organize_desktop(desktop_path)
    print("Done! Your Desktop is now clean 🎉")