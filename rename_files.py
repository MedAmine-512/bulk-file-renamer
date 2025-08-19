import os
import argparse

def rename_files(folder_path, base_name, start, dry_run):
    if not os.path.isdir(folder_path):
        print(f"[-] Error: '{folder_path}' is not a valid folder.")
        return

    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    files.sort()

    for idx, filename in enumerate(files, start=start):
        old_path = os.path.join(folder_path, filename)
        _, ext = os.path.splitext(filename)
        new_filename = f"{base_name}_{idx}{ext}"
        new_path = os.path.join(folder_path, new_filename)

        if dry_run:
            print(f"[+]  {filename} → {new_filename}")
        else:
            os.rename(old_path, new_path)
            print(f" Renamed: {filename} → {new_filename}")

    

def main():
    parser = argparse.ArgumentParser(description="Rename files in a folder to a base_name with numbering.")
    parser.add_argument("folder_path", help="Path to the folder containing files to rename.")
    parser.add_argument("base_name", help="Base name to use for renamed files.")
    parser.add_argument("--start", type=int, default=1, help="Starting number for file names (default: 1).")
    parser.add_argument("--dry-run", action="store_true", help="Preview the renaming without changing files.")

    args = parser.parse_args()

    rename_files(args.folder_path, args.base_name, args.start, args.dry_run)

if __name__ == "__main__":
    main()
