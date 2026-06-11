 Python File Organizer (Smart & Optimized File Management)

A highly optimized Python script designed to automatically organize messy directories (like `Downloads`) by sorting files into subdirectories based on their extensions. This project demonstrates practical usage of Python's modern `pathlib` and `shutil` libraries, highlighting efficient data structures and clean code principles.

## ✨ Features
- **High-Performance Organization:** Uses a **Reverse Mapping (Hash Table)** approach to achieve $O(1)$ time complexity for extension lookup, ensuring blazing-fast performance even with thousands of files.
- **Smart Collision Handling:** Includes a dedicated, recursive-like naming function (`get_unique_path`) that automatically appends a counter to filenames if a file with the same name already exists in *any* destination folder, preventing data overwrites.
- **Automatic Categorization:** Groups files into dedicated folders (`Images`, `Documents`, `Codes`, `Archives`, `Videos`, etc.).
- **Cross-Platform Compatibility:** Works seamlessly on Windows, Linux, and macOS thanks to pure `pathlib` implementation.
- **Robust Error Handling:** Validates directory existence and handles system-level move exceptions gracefully without crashing.
- **Fallback Category:** Files with unrecognized extensions are automatically sorted into an `Others` folder.

## 🚀 How to Use

### Prerequisites
- Python 3.6 or higher.
- Uses Python standard libraries (`shutil`, `pathlib`, `sys`). No external dependencies required!

### Steps

1. **Run via Command-Line (CLI):**
   You can pass any target directory path as an argument when running the script:
   ```bash
   python organizer.py /path/to/your/messy/folder


