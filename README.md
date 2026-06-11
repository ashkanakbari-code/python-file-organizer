# Python File Organizer (Smart File Management)

A Python script designed to automatically organize messy directories (like `Downloads`) by sorting files into subdirectories based on their extensions. This project demonstrates practical usage of Python's `shutil` and `pathlib` libraries, as well as core file system concepts in Linux/Unix environments.

## ✨ Features
- **Automatic Categorization:** Moves files into dedicated folders (Images, Documents, Codes, Archives, Videos, etc.).
- **Robust `shutil` Usage:** Utilizes `shutil.move` to handle file operations safely, including cross-drive moves.
- **Collision Handling:** Automatically appends a number to filenames if a file with the same name already exists in the destination.
- **Cross-Platform:** Works seamlessly on Windows, Linux, and macOS.
- **Error Handling:** Provides clear feedback messages for errors or empty directories.
- **Fallback Category:** Files with unknown extensions are moved to an `Others` folder.

## 🚀 How to Use

### Prerequisites
- Python 3.6 or higher
- Standard libraries (`os`, `shutil`, `pathlib`) are included by default.

### Steps

1. **Clone/Download the Project:**
   Save the `organizer.py` and `README.md` files in a new project folder.

2. **Specify the Target Directory:**
   - **Method A (Default):** Run the script without arguments. It defaults to the `Downloads` folder in your user home directory.
   - **Method B (Custom Path):** You can edit the `folder` variable inside `organizer.py` (around line 86) to point to any directory:
```python
folder = Path(r"C:\Users\YourName\Downloads")  # Windows path
# folder = Path("/home/username/Documents")   # Linux path


