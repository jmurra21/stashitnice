# StashItNice

[![PyPI version](https://badge.fury.io/py/stashitnice.svg)](https://badge.fury.io/py/stashitnice)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://github.com/jmurra21/stashitnice/workflows/Tests/badge.svg)](https://github.com/jmurra21/stashitnice/actions)

A Python package for efficient data organization, caching, and storage management. StashItNice provides a simple yet powerful interface for storing, retrieving, and organizing your data with built-in data integrity checking and automatic cleanup features.

## Features

- **Easy Data Storage**: Store and retrieve data with simple key-based access
- **Data Organization**: Organize data into categories for better structure
- **Data Integrity**: Built-in SHA256 hashing for data verification
- **Automatic Cleanup**: Remove old or corrupted data automatically
- **Flexible Storage**: JSON-based storage with custom storage paths
- **Type Hints**: Full type annotation support for better IDE experience
- **Cross-platform**: Works on Windows, macOS, and Linux

## Installation

```bash
pip install stashitnice
```

Or from source:

```bash
git clone https://github.com/jmurra21/stashitnice.git
cd stashitnice
pip install -e .
```

## Quick Start

```python
from stashitnice import StashItNice

# Initialize with default storage path
stash = StashItNice()

# Store some data
stash.store("user_preferences", {
    "theme": "dark",
    "language": "en",
    "notifications": True
}, category="config")

# Retrieve data
preferences = stash.retrieve("user_preferences")
print(preferences)  # {'theme': 'dark', 'language': 'en', 'notifications': True}

# List all items
all_items = stash.list_items()
print(all_items)  # ['user_preferences']

# List items in a specific category
config_items = stash.list_items("config")
print(config_items)  # ['user_preferences']

# Delete data
success = stash.delete("user_preferences")
print(success)  # True
```

## Advanced Usage

### Custom Storage Path

```python
# Use a custom storage directory
stash = StashItNice(storage_path="/path/to/my/data")
```

### Data Organization

```python
from stashitnice import organize_data

# Organize raw data into categories
raw_data = {
    "username": "john_doe",
    "email": "john@example.com",
    "age": 30,
    "preferences": {"theme": "dark"},
    "settings": {"notifications": True}
}

structure = {
    "username": "profile",
    "email": "profile",
    "age": "profile",
    "preferences": "config",
    "settings": "config"
}

organized = organize_data(raw_data, structure)
# Result:
# {
#   "profile": {"username": "john_doe", "email": "john@example.com", "age": 30},
#   "config": {"preferences": {"theme": "dark"}, "settings": {"notifications": True}}
# }
```

### Cache Cleanup

```python
from stashitnice import cleanup_cache

# Clean up cache files older than 24 hours
cleaned = cleanup_cache("./cache", max_age_hours=24)
print(f"Cleaned up {cleaned} files")
```

## API Reference

### StashItNice Class

#### `__init__(storage_path="./stash_data")`

Initialize StashItNice with a storage path.

**Parameters:**
- `storage_path` (str): Path where data will be stored (default: "./stash_data")

#### `store(key, data, category="default")`

Store data with a key and optional category.

**Parameters:**
- `key` (str): Unique identifier for the data
- `data` (Any): Data to store (will be JSON serialized)
- `category` (str): Category for organization (default: "default")

**Returns:**
- `str`: SHA256 hash of the stored data

#### `retrieve(key)`

Retrieve data by key.

**Parameters:**
- `key` (str): Key of the data to retrieve

**Returns:**
- `Any`: Retrieved data or None if key doesn't exist

#### `list_items(category=None)`

List all stored item keys.

**Parameters:**
- `category` (str, optional): Category to filter by

**Returns:**
- `List[str]`: List of item keys

#### `delete(key)`

Delete data by key.

**Parameters:**
- `key` (str): Key of the data to delete

**Returns:**
- `bool`: True if deleted successfully, False otherwise

#### `cleanup(max_age_days=30)`

Clean up old or corrupted items.

**Parameters:**
- `max_age_days` (int): Maximum age in days for items to keep (default: 30)

**Returns:**
- `int`: Number of items cleaned up

### Utility Functions

#### `organize_data(data, structure)`

Organize data according to a specified structure.

#### `cleanup_cache(cache_dir, max_age_hours=24)`

Clean up cache files older than specified hours.

#### `get_directory_size(path)`

Calculate total size of a directory in bytes.

#### `format_size(size_bytes)`

Format bytes into human readable format.

#### `ensure_directory(path)`

Ensure a directory exists, creating it if necessary.

## Development

### Setup

```bash
git clone https://github.com/jmurra21/stashitnice.git
cd stashitnice
pip install -e ".[dev]"
```

### Running Tests

```bash
pytest
```

### Code Quality

```bash
# Format code
black stashitnice/
isort stashitnice/

# Lint code
flake8 stashitnice/

# Type checking
mypy stashitnice/
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`pytest`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Changelog

### v0.1.0 (2024-XX-XX)
- Initial release
- Basic data storage and retrieval functionality
- Data integrity checking with SHA256
- Category-based organization
- Automatic cleanup utilities
- Comprehensive type hints and documentation
