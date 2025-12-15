from typing import List, Dict
from backend.models.sku import SKU, OrientationType
from backend.models.bay import Bay
from backend.phase2_allocator.utils import shelf_priority

def allocate_facings(
    skus: List[SKU],
    bay: Bay,
    scores: List[Dict]
) -> Dict:
    """
    Phase 2: Vertical bay allocation.
    One facing per SKU, distributed across shelves by priority.
    """

    score_map = {s["sku_id"]: s["score"] for s in scores}

    ranked_skus = sorted(
        skus,
        key=lambda s: score_map.get(s.id, 0),
        reverse=True
    )

    shelves_sorted = sorted(
        bay.shelves,
        key=lambda s: shelf_priority(s.level),
        reverse=True
    )

    allocations = {s.id: [] for s in bay.shelves}
    shelf_index = 0

    for sku in ranked_skus:
        shelf = shelves_sorted[shelf_index % len(shelves_sorted)]

        if sku.width_mm > shelf.shelf_width_mm:
            continue

        allocations[shelf.id].append({
            "sku_id": sku.id,
            "orientation": OrientationType.FRONT,
            "facings": 1,
            "width_mm": sku.width_mm
        })

        shelf_index += 1

    return {
        "bay_id": bay.id,
        "allocations": allocations
    }
