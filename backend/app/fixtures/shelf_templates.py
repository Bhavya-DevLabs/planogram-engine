"""
Shelf Templates Dataset
Production-grade template values for the Dynamic Planogram Engine.

Used by:
- Phase 1 (UI visual reference only)
- Phase 2 Allocator (depth, height, weight rules)
- Phase 3 Placer (geometry + packability)
- Phase 4 Optimizer (constraint evaluation)

All fields can be edited later through the UI.
"""

SHELF_TEMPLATES = {

    # ---------------------------------------------------------
    # 1. Standard Retail Shelf (FMCG)
    # ---------------------------------------------------------
    "Retail_Standard": {
        "id": "STD-SHELF-01",

        # --- Physical Dimensions (REALISTIC) ---
        "shelf_width_mm": 900,        # standard 3-ft gondola section
        "shelf_depth_mm": 350,        # FMCG shelf depth
        "shelf_height_mm": 300,       # FIXED (was 55 mm) – realistic vertical clearance

        # --- Load Capacity ---
        "max_weight_kg": 40,

        # --- Orientation Rules ---
        "allowed_orientations": ["Front", "Side"],

        # --- Edge Conditions ---
        "front_lip_mm": 8,
        "back_gap_mm": 5,

        # --- UI Visualisation ---
        "visual_color": "#D9D9D9",
        "visual_width_px": 450,       # width / 2 scaling
        "visual_height_px": 150,      # height / 2 scaling
        "visual_depth_px": 175,       # depth / 2 scaling

        # --- Placement Restrictions ---
        "blocked_zones": [
            {
                "x_start_mm": 0,
                "x_end_mm": 50,
                "reason": "Signage placement – do not place products here"
            }
        ],

        "shelf_level": 1
    },

    # ---------------------------------------------------------
    # 2. Deep Retail Shelf (Beverages / Household / Bulk)
    # ---------------------------------------------------------
    "Retail_Deep": {
        "id": "DEEP-SHELF-01",

        # --- Physical Dimensions ---
        "shelf_width_mm": 1200,       # 4-ft wide
        "shelf_depth_mm": 450,        # deeper shelves for bottles, jars, oils
        "shelf_height_mm": 350,       # FIXED (was 55 mm) – realistic

        # --- Load Capacity ---
        "max_weight_kg": 60,

        # --- Orientation Flexibility ---
        "allowed_orientations": ["Front", "Side", "Flat"],

        # --- Edge Conditions ---
        "front_lip_mm": 10,
        "back_gap_mm": 5,

        # --- UI Visualisation ---
        "visual_color": "#C9C9C9",
        "visual_width_px": 600,       # width / 2 scaling
        "visual_height_px": 175,      # height / 2 scaling
        "visual_depth_px": 225,       # depth / 2 scaling

        # --- Blocked Zones ---
        "blocked_zones": [
            {
                "x_start_mm": 580,
                "x_end_mm": 620,
                "reason": "Center support beam – placement restricted"
            }
        ],

        "shelf_level": 2
    }
}
