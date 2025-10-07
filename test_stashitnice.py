"""
Basic tests for StashItNice package.
"""

import tempfile
import shutil
import os
from pathlib import Path

# Add the package to the path for testing
import sys
sys.path.insert(0, str(Path(__file__).parent))

from stashitnice import StashItNice, organize_data, cleanup_cache


def test_basic_functionality():
    """Test basic store and retrieve functionality."""
    with tempfile.TemporaryDirectory() as temp_dir:
        stash = StashItNice(storage_path=temp_dir)

        # Test data
        test_data = {"name": "test", "value": 42}

        # Store data
        key = "test_key"
        category = "test_category"
        data_hash = stash.store(key, test_data, category)

        assert data_hash is not None
        assert len(data_hash) == 64  # SHA256 hash length

        # Retrieve data
        retrieved = stash.retrieve(key)
        assert retrieved == test_data

        # List items
        items = stash.list_items()
        assert key in items

        # List items by category
        category_items = stash.list_items(category)
        assert key in category_items

        # Delete data
        success = stash.delete(key)
        assert success

        # Verify deletion
        assert stash.retrieve(key) is None


def test_organize_data():
    """Test data organization utility."""
    data = {
        "name": "John",
        "age": 30,
        "city": "New York",
        "preferences": {"theme": "dark"},
        "settings": {"notifications": True}
    }

    structure = {
        "name": "profile",
        "age": "profile",
        "city": "profile",
        "preferences": "config",
        "settings": "config"
    }

    organized = organize_data(data, structure)

    expected = {
        "profile": {"name": "John", "age": 30, "city": "New York"},
        "config": {"preferences": {"theme": "dark"}, "settings": {"notifications": True}}
    }

    assert organized == expected


def test_cleanup_cache():
    """Test cache cleanup utility."""
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create some test files
        test_file = Path(temp_dir) / "test.txt"
        test_file.write_text("test content")

        # Clean up files (should remove nothing since they're new)
        cleaned = cleanup_cache(temp_dir, max_age_hours=24)
        assert cleaned == 0

        # Verify file still exists
        assert test_file.exists()


if __name__ == "__main__":
    test_basic_functionality()
    test_organize_data()
    test_cleanup_cache()
    print("All tests passed!")
