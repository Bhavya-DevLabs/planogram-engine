from backend.phase2_allocator.allocator import allocate_facings
from backend.models.sku import SKU
from backend.models.shelf import Shelf
from backend.fixtures.product_templates import PRODUCT_TEMPLATES
from backend.fixtures.shelf_templates import SHELF_TEMPLATES
from backend.phase1_scorer.logic import calculate_scores

# Build SKU objects
skus = []
for category, items in PRODUCT_TEMPLATES.items():
    for obj in items:
        skus.append(SKU(**obj))

# Build Shelf objects
shelves = []
for key, data in SHELF_TEMPLATES.items():
    shelves.append(Shelf(**data))

# Run Phase 1 scoring
scores = calculate_scores(skus)

print("Running allocator...")

out = allocate_facings(skus, shelves, scores)
print(out)
