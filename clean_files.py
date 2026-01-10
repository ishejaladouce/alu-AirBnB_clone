#!/usr/bin/python3
"""
Clean all Python files of trailing whitespace
"""
import os
import glob

def clean_file(filepath):
    """Remove trailing whitespace and ensure newline at end"""
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Remove trailing whitespace from each line
    cleaned = [line.rstrip() + '\n' for line in lines]

    # Remove empty lines at end
    while cleaned and cleaned[-1] == '\n':
        cleaned.pop()

    # Ensure exactly one newline at end
    if cleaned:
        cleaned[-1] = cleaned[-1].rstrip('\n')

    # Write back
    with open(filepath, 'w', encoding='utf-8') as f:
        f.writelines(cleaned)
        f.write('\n')

    print(f"Cleaned: {filepath}")

# Get all Python files
python_files = []
python_files.extend(glob.glob("models/*.py"))
python_files.extend(glob.glob("models/engine/*.py"))
python_files.extend(glob.glob("tests/**/*.py", recursive=True))

# Clean each file
for filepath in python_files:
    clean_file(filepath)

print(f"\nCleaned {len(python_files)} files")
print("Run 'pycodestyle models/base_model.py models/engine/file_storage.py' to verify")
