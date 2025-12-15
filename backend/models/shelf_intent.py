from typing import List, Optional
from pydantic import BaseModel
from enum import Enum


class ShelfTag(str, Enum):
    eye_level = "eye_level"
    core = "core"
    value = "value"
    bulk = "bulk"
    kids = "kids"
    tail = "tail"


class ShelfIntent(BaseModel):
    shelf_id: int
    tag: str

    allowed_segments: List[str]
    allowed_strategic_flags: List[str]

    allow_bulk: bool = False
    allow_heavy: bool = False
    allow_kids: bool = False

    max_height_mm: Optional[int] = None
    allowed_orientations: List[str]

    priority: int
