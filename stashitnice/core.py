"""
Core functionality for StashItNice package.
"""

import os
import json
import hashlib
from typing import Any, Dict, List, Optional
from pathlib import Path


class StashItNice:
    """
    Main class for StashItNice - A data organization and caching utility.

    This class provides methods for storing, retrieving, and managing data
    with automatic organization and cleanup features.
    """

    def __init__(self, storage_path: str = "./stash_data"):
        """
        Initialize StashItNice with a storage path.

        Args:
            storage_path (str): Path where data will be stored
        """
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)
        self._metadata_file = self.storage_path / ".metadata.json"
        self._metadata = self._load_metadata()

    def _load_metadata(self) -> Dict[str, Any]:
        """Load metadata from storage."""
        if self._metadata_file.exists():
            try:
                with open(self._metadata_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                pass
        return {"items": {}, "version": "1.0"}

    def _save_metadata(self):
        """Save metadata to storage."""
        try:
            with open(self._metadata_file, 'w') as f:
                json.dump(self._metadata, f, indent=2)
        except IOError:
            pass

    def store(self, key: str, data: Any, category: str = "default") -> str:
        """
        Store data with a key and optional category.

        Args:
            key (str): Unique identifier for the data
            data (Any): Data to store (will be JSON serialized)
            category (str): Category for organization

        Returns:
            str: Hash of the stored data for verification
        """
        # Create category directory if it doesn't exist
        category_path = self.storage_path / category
        category_path.mkdir(exist_ok=True)

        # Generate data hash for integrity checking
        data_str = json.dumps(data, sort_keys=True)
        data_hash = hashlib.sha256(data_str.encode()).hexdigest()

        # Store data
        file_path = category_path / f"{key}.json"
        try:
            with open(file_path, 'w') as f:
                json.dump({
                    "data": data,
                    "hash": data_hash,
                    "timestamp": str(Path(file_path).stat().st_mtime) if file_path.exists() else None
                }, f, indent=2)

            # Update metadata
            self._metadata["items"][key] = {
                "category": category,
                "hash": data_hash,
                "size": len(data_str)
            }
            self._save_metadata()

            return data_hash
        except IOError as e:
            raise IOError(f"Failed to store data: {e}")

    def retrieve(self, key: str) -> Optional[Any]:
        """
        Retrieve data by key.

        Args:
            key (str): Key of the data to retrieve

        Returns:
            Any or None: Retrieved data or None if key doesn't exist
        """
        if key not in self._metadata["items"]:
            return None

        item_info = self._metadata["items"][key]
        file_path = self.storage_path / item_info["category"] / f"{key}.json"

        try:
            with open(file_path, 'r') as f:
                stored = json.load(f)

            # Verify data integrity
            data_str = json.dumps(stored["data"], sort_keys=True)
            current_hash = hashlib.sha256(data_str.encode()).hexdigest()

            if current_hash != stored["hash"]:
                print(f"Warning: Data integrity check failed for key '{key}'")

            return stored["data"]
        except (IOError, json.JSONDecodeError, KeyError):
            return None

    def list_items(self, category: str = None) -> List[str]:
        """
        List all stored item keys.

        Args:
            category (str, optional): Category to filter by

        Returns:
            List[str]: List of item keys
        """
        if category:
            category_path = self.storage_path / category
            if not category_path.exists():
                return []
            return [f.stem for f in category_path.glob("*.json")]

        return list(self._metadata["items"].keys())

    def delete(self, key: str) -> bool:
        """
        Delete data by key.

        Args:
            key (str): Key of the data to delete

        Returns:
            bool: True if deleted successfully, False otherwise
        """
        if key not in self._metadata["items"]:
            return False

        item_info = self._metadata["items"][key]
        file_path = self.storage_path / item_info["category"] / f"{key}.json"

        try:
            if file_path.exists():
                file_path.unlink()

            # Remove from metadata
            del self._metadata["items"][key]
            self._save_metadata()

            return True
        except (IOError, KeyError):
            return False

    def cleanup(self, max_age_days: int = 30) -> int:
        """
        Clean up old or corrupted items.

        Args:
            max_age_days (int): Maximum age in days for items to keep

        Returns:
            int: Number of items cleaned up
        """
        import time
        current_time = time.time()
        max_age_seconds = max_age_days * 24 * 60 * 60

        cleaned_count = 0
        keys_to_remove = []

        for key, item_info in self._metadata["items"].items():
            file_path = self.storage_path / item_info["category"] / f"{key}.json"

            try:
                # Check if file exists and is not too old
                if file_path.exists():
                    file_age = current_time - file_path.stat().st_mtime
                    if file_age > max_age_seconds:
                        file_path.unlink()
                        keys_to_remove.append(key)
                        cleaned_count += 1
                else:
                    # File missing but metadata exists
                    keys_to_remove.append(key)
                    cleaned_count += 1

            except (IOError, OSError):
                # File corrupted or inaccessible
                keys_to_remove.append(key)
                cleaned_count += 1

        # Clean up metadata
        for key in keys_to_remove:
            self._metadata["items"].pop(key, None)

        if keys_to_remove:
            self._save_metadata()

        return cleaned_count
