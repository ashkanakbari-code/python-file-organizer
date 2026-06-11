import os
import shutil
from pathlib import Path

def organize_files(directory_path):
    """
    Organizes files in a specified directory by moving them into
    subdirectories based on their file extensions.
    """
    target_dir = Path(directory_path)

    if not target_dir.exists():
        print(f"Error: Directory {directory_path} does not exisit.")
        return
    
    if not target_dir.is_dir():
        print(f"Error: {directory_path} is not a directory.")
        return
    
    print(f" Scaninng directory: {target_dir}")

    categories = {
    'Images': {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'},
    'Documents': {'.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'},
    'Music': {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'},
    'Videos': {'.mp4', '.mkv', '.avi', '.mov', '.webm', '.flv', '.wmv'},
    'Codes': {'.py', '.js', '.html', '.css', '.java', '.cpp', '.c'},
    'Archives': {'.zip', '.rar', '.7z', '.tar', '.gz'},
    'DiskImages': {'.iso', '.img'},
    'Packages': {'.deb', '.rpm'},
    'Executables': {'.exe', '.msi', '.appimage', '.run'},
    'Fonts': {'.ttf', '.otf', '.woff', '.woff2'},
    'Torrents': {'.torrent'},
    'Others': set()
    }

    
    files = [f for f in target_dir.iterdir() if f.is_file()]

    if not files:
        print(f"No files found to process.")
        return
    
    print(f"Total files found: {len(files)}\n")

    for file_path in files:
        suffix = file_path.suffix.lower()
        moved = False

        for category, extensions in categories.items():
            if suffix in extensions:
                dest_folder = target_dir / category
                dest_folder.mkdir(exist_ok=True)
                
                dest_path = dest_folder / file_path.name

                if dest_path.exists():
                    print(f"File {file_path.name} already exist in {category}.Skipping.")
                    continue
                try:
                    shutil.move(str(file_path), str(dest_path))
                    print(f"Moved: {file_path.name} -> {category}/")
                    moved = True
                    break
                except Exception as e:
                    print(f"Error moving {file_path.name}: {e}")
                    moved = False
        
        if not moved:
            others_folder = target_dir / 'Others'
            others_folder.mkdir(exist_ok=True)
            dest_path = others_folder / file_path.name

            if dest_path.exists():
                stem = file_path.stem
                suffix = file_path.suffix
                counter = 1
                while dest_path.exists():
                    new_name = f"{stem}_{counter}{suffix}"
                    dest_path = others_folder / new_name
                    counter += 1
            try:
                shutil.move(str(file_path), str(dest_path))
                print(f"Moved (Others): {file_path.name} -> Others/")
            except Exception as e:
                print(f"Error moving {file_path.name}: {e}")

    print("\nFile organization process completed!")

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        folder = sys.argv[1]
    else:
        home = Path.home()
        folder = home / "Downloads"

        # Optional: Uncomment and update below for specific custom paths
        # folder = Path(r"C:\Users\YourName\Downloads")  # Windows
        # folder = Path("/home/username/Downloads")      # Linux/Mac
    
    organize_files(folder)