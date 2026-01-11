#!/usr/bin/python3
"""City module - defines the City class."""
from models.base_model import BaseModel


class City(BaseModel):
    """City class for storing city information."""

    state_id = ""
    name = ""
