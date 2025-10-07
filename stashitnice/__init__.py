"""
StashItNice - A Python package for organizing and managing data efficiently.

This package provides utilities for data organization, caching, and storage management.
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

from .core import StashItNice
from .utils import organize_data, cleanup_cache

__all__ = ["StashItNice", "organize_data", "cleanup_cache"]
