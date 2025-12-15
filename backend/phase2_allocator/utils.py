from backend.models.shelf import ShelfLevel

SHELF_PRIORITY = {
    ShelfLevel.EYE: 1.30,
    ShelfLevel.WAIST: 1.20,
    ShelfLevel.UPPER: 1.05,
    ShelfLevel.LOWER: 1.00,
    ShelfLevel.BOTTOM: 0.90,
    ShelfLevel.TOP: 0.85,
}

def shelf_priority(level: ShelfLevel) -> float:
    return SHELF_PRIORITY[level]
