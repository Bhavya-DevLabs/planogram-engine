from typing import List
from backend.models.shelf import Shelf

class Bay:
    def __init__(self, bay_id: str, shelves: List[Shelf]):
        if len(shelves) != 6:
            raise ValueError("A bay must have exactly 6 shelves")

        self.id = bay_id
        self.shelves = shelves

    @property
    def width_mm(self) -> float:
        return self.shelves[0].shelf_width_mm
