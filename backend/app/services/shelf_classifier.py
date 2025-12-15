from typing import Dict, List

from ..models.shelf_intent import ShelfIntent
from ..models.sku import SKU


def classify_skus_to_shelves(
    skus: List[SKU],
    shelf_intents: List[ShelfIntent],
) -> Dict[int, List[SKU]]:
    """
    Deterministically assigns each SKU to exactly one shelf
    based on shelf intent priority and SKU attributes.
    """

    shelf_map: Dict[int, List[SKU]] = {
        shelf.shelf_id: [] for shelf in shelf_intents
    }

    # Lower priority value = higher precedence
    sorted_shelves = sorted(
        shelf_intents,
        key=lambda shelf: shelf.priority
    )

    # Mandatory tail shelf
    tail_shelf = None
    for shelf in shelf_intents:
        if shelf.tag == "tail":
            tail_shelf = shelf
            break

    if tail_shelf is None:
        raise ValueError("Tail shelf must be defined")

    for sku in skus:
        assigned = False

        for shelf in sorted_shelves:
            if sku.segment not in shelf.allowed_segments:
                continue

            if sku.strategic_flag not in shelf.allowed_strategic_flags:
                continue

            if sku.bulk_pack and not shelf.allow_bulk:
                continue

            if sku.heavy_pack and not shelf.allow_heavy:
                continue

            if sku.segment == "Kids" and not shelf.allow_kids:
                continue

            if shelf.max_height_mm is not None and sku.height_mm > shelf.max_height_mm:
                continue

            shelf_map[shelf.shelf_id].append(sku)
            assigned = True
            break

        if not assigned:
            shelf_map[tail_shelf.shelf_id].append(sku)

    return shelf_map
