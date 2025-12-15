"""
PLANOGRAM ENGINE – MASTER SYSTEM TEST
Single-file, foolproof integration test.

Runs:
1. SKU fixture validation
2. Shelf fixture validation
3. Phase 1 scoring
4. Phase 2 allocation
5. Full audit print
"""

from backend.models.sku import SKU
from backend.models.shelf import Shelf
from backend.phase1_scorer.logic import calculate_scores
from backend.phase2_allocator.allocator import allocate_facings

# IMPORTANT:
# Your fixtures LIVE UNDER backend/app/fixtures
from backend.app.fixtures.product_templates import PRODUCT_TEMPLATES
from backend.app.fixtures.shelf_templates import SHELF_TEMPLATES


print("""
=====================================
   PLANOGRAM ENGINE – MASTER TEST
   FULL SYSTEM + AUDIT REPORT
=====================================
""")

# -------------------------------------------------
# TEST 1: SKU Template Validation
# -------------------------------------------------
print("--- TEST 1: SKU Template Validation ---")

valid_skus = []
for sku_id, sku_dict in PRODUCT_TEMPLATES.items():
    sku = SKU(**sku_dict)
    valid_skus.append(sku)

print(f"✔ Loaded & validated {len(valid_skus)} SKUs successfully.")


# -------------------------------------------------
# TEST 2: Shelf Template Validation
# -------------------------------------------------
print("\n--- TEST 2: Shelf Template Validation ---")

valid_shelves = []
for shelf_id, shelf_dict in SHELF_TEMPLATES.items():
    shelf = Shelf(**shelf_dict)
    valid_shelves.append(shelf)

print(f"✔ Loaded & validated {len(valid_shelves)} shelves successfully.")


# -------------------------------------------------
# TEST 3: Phase 1 Scorer
# -------------------------------------------------
print("\n--- TEST 3: Phase 1 Scorer ---")

scores = calculate_scores(valid_skus)

assert isinstance(scores, list)
assert len(scores) == len(valid_skus)

print(f"✔ Scored {len(scores)} SKUs successfully.")
print("✔ Phase 1 scoring output structure verified.")


# -------------------------------------------------
# TEST 4: Phase 2 Allocator
# -------------------------------------------------
print("\n[TEST] Phase 2: Allocator...")

alloc_results = allocate_facings(
    valid_skus,
    valid_shelves,
    scores
)

assert alloc_results is not None
assert isinstance(alloc_results, dict)

print("✔ Allocation completed.")


# -------------------------------------------------
# FULL AUDIT REPORT
# -------------------------------------------------
print("""
=====================================
 FULL SKU → SCORE → ALLOCATION REPORT
=====================================
""")

score_lookup = {s["sku_id"]: s for s in scores}

allocation_lookup = {}
for shelf_id, shelf_data in alloc_results.items():
    for alloc in shelf_data.get("allocations", []):
        allocation_lookup[alloc["sku_id"]] = {
            "shelf_id": shelf_id,
            **alloc
        }

for sku in valid_skus:
    sku_id = sku.id
    score = score_lookup.get(sku_id)
    alloc = allocation_lookup.get(sku_id)

    print("-------------------------------------")
    print(f"SKU: {sku_id}")
    print("-------------------------------------")

    print("ATTRIBUTES")
    print(f"  Brand: {sku.brand}")
    print(f"  Variant: {sku.variant}")
    print(f"  Segment: {sku.segment}")
    print(f"  Strategic Flag: {sku.strategic_flag}")
    print(f"  Must Stock: {sku.must_stock}")
    print(f"  Heavy Pack: {sku.heavy_pack}")
    print(f"  Bulk Pack: {sku.bulk_pack}")
    print(
        f"  Dimensions (W×H×D mm): "
        f"{sku.width_mm} × {sku.height_mm} × {sku.depth_mm}"
    )

    print("\nSCORING")
    print(f"  Final Score: {score['score']:.4f}")
    for k, v in score["components"].items():
        print(f"  {k.replace('_', ' ').title()}: {v}")

    print("\nALLOCATION")
    if alloc:
        width_used = alloc["facings"] * sku.width_mm
        print(f"  Shelf: {alloc['shelf_id']}")
        print(f"  Orientation: {alloc['orientation']}")
        print(f"  Facings: {alloc['facings']}")
        print(f"  Total Units: {alloc['total_units']}")
        print(f"  Width Consumed (mm): {width_used}")
    else:
        print("  ❌ Not Allocated")
        print("  Reason: Insufficient score / space / constraints")

print("""
=====================================
 SHELF UTILIZATION SUMMARY
=====================================
""")

for shelf in valid_shelves:
    shelf_result = alloc_results.get(shelf.id, {})
    metrics = shelf_result.get("metrics", {})

    print(f"Shelf {shelf.id}")
    print(f"  Used Width (mm): {metrics.get('used_width_mm', 0)}")
    print(f"  Utilization (%): {metrics.get('utilization_pct', 0)}")
    print(f"  SKUs Placed: {metrics.get('item_count', 0)}")
    print("")

print("""
=====================================
 ALL TESTS + AUDIT COMPLETED
 Engine state is fully inspectable.
=====================================
""")
