import os
from typing import List
from pathlib import Path

def ensure_directory_exists(path: str) -> None:
    """Ensure that a directory exists, create it if it doesn't."""
    os.makedirs(path, exist_ok=True)

def get_supported_file_extensions() -> List[str]:
    """Return a list of supported file extensions."""
    return [".pdf", ".txt"]

def is_supported_file(filename: str) -> bool:
    """Check if a file is supported based on its extension."""
    return any(filename.lower().endswith(ext) for ext in get_supported_file_extensions())

def get_file_paths(directory: str) -> List[str]:
    """Get all supported files from a directory."""
    files = []
    for file in os.listdir(directory):
        if is_supported_file(file):
            files.append(os.path.join(directory, file))
    return files 