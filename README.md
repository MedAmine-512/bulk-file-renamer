# Bulk File Renamer

A simple and flexible Python script to batch rename files in a folder using a custom base name and automatic numbering.

## Features

Rename all files in a folder to a pattern like: picture_1.jpg, picture_2.png, etc.

Automatically keeps original file extensions

Optional starting number (--start)

Optional dry run (--dry-run) to preview changes before renaming

## Requirements

Python 3.6 or newer
(No external libraries required)

## Installation

You can clone the repository or download the script directly:

```bash
git clone https://github.com/MedAmine-512/bulk-file-renamer.git
cd bulk-file-renamer
```

## Usage

```bash
python rename_files.py <folder_path> <base_name> [--start N] [--dry-run]
```

### Positional Arguments

- folder_path – Path to the folder containing files to rename

- base_name – The base name to use (e.g., picture, img, document)

### Optional Arguments

- --start N – Start numbering from this number (default: 1)

- --dry-run – Preview the renaming without making changes

## Examples

Basic rename:

```bash
python rename_files.py "C:\Users\You\Pictures" picture
```

Result:

```bash
picture_1.jpg
picture_2.png
picture_3.gif
...
```

Start numbering at 10:

```bash
python rename_files.py ./downloads photo --start 10
```

Preview before renaming:

```bash
python rename_files.py ./downloads photo --dry-run
```

## Notes

- Files are renamed in alphabetical order.

- This script only renames files, not folders.

- Always run a --dry-run first to avoid accidental overwrites.
