"""
Utility functions for StashItNice package.
"""

import os
import shutil
from typing import Any, Dict, List
from pathlib import Path


def organize_data(data: Dict[str, Any], structure: Dict[str, str]) -> Dict[str, Any]:
    """
    Organize data according to a specified structure.

    Args:
        data (Dict[str, Any]): Raw data to organize
        structure (Dict[str, str]): Structure mapping field names to categories

    Returns:
        Dict[str, Any]: Organized data grouped by categories
    """
    organized = {}

    for field, category in structure.items():
        if field in data:
            if category not in organized:
                organized[category] = {}
            organized[category][field] = data[field]

    return organized


def cleanup_cache(cache_dir: str, max_age_hours: int = 24) -> int:
    """
    Clean up cache files older than specified hours.

    Args:
        cache_dir (str): Path to cache directory
        max_age_hours (int): Maximum age in hours

    Returns:
        int: Number of files cleaned up
    """
    import time

    cache_path = Path(cache_dir)
    if not cache_path.exists():
        return 0

    current_time = time.time()
    max_age_seconds = max_age_hours * 60 * 60

    cleaned_count = 0

    for file_path in cache_path.rglob("*"):
        if file_path.is_file():
            try:
                file_age = current_time - file_path.stat().st_mtime
                if file_age > max_age_seconds:
                    file_path.unlink()
                    cleaned_count += 1
            except (IOError, OSError):
                # Skip files that can't be accessed or deleted
                continue

    return cleaned_count


def get_directory_size(path: str) -> int:
    """
    Calculate total size of a directory in bytes.

    Args:
        path (str): Path to directory

    Returns:
        int: Total size in bytes
    """
    total_size = 0
    path_obj = Path(path)

    if not path_obj.exists():
        return 0

    for file_path in path_obj.rglob("*"):
        if file_path.is_file():
            try:
                total_size += file_path.stat().st_size
            except (IOError, OSError):
                continue

    return total_size


def format_size(size_bytes: int) -> str:
    """
    Format bytes into human readable format.

    Args:
        size_bytes (int): Size in bytes

    Returns:
        str: Human readable size string
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes".1f"} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes".1f"} PB"


def ensure_directory(path: str) -> bool:
    """
    Ensure a directory exists, creating it if necessary.

    Args:
        path (str): Directory path to create

    Returns:
        bool: True if directory exists or was created successfully
    """
    try:
        Path(path).mkdir(parents=True, exist_ok=True)
        return True
    except (IOError, OSError):
        return False
