#!/usr/bin/python3
"""Models package initialization - creates a unique FileStorage instance."""
from models.engine.file_storage import FileStorage

storage = FileStorage()
storage.reload()
