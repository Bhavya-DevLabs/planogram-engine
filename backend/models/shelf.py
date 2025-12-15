from enum import Enum
from typing import List

class ShelfLevel(Enum):
    TOP = 1
    UPPER = 2
    EYE = 3
    WAIST = 4
    LOWER = 5
    BOTTOM = 6

class Shelf:
    def __init__(
        self,
        shelf_id: str,
        level: ShelfLevel,
        shelf_width_mm: float,
        shelf_depth_mm: float,
        shelf_height_mm: float,
        allowed_orientations: List
    ):
        self.id = shelf_id
        self.level = level
        self.shelf_width_mm = shelf_width_mm
        self.shelf_depth_mm = shelf_depth_mm
        self.shelf_height_mm = shelf_height_mm
        self.allowed_orientations = allowed_orientations
