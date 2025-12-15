"""
PRODUCT_TEMPLATES
Production-ready SKU template definitions for the Planogram Engine.

All values are valid against:
- backend/models/sku.py
- UI visualisation requirements
- Physical & business rule validators

Each category contains multiple SKUs with full attribute sets.
"""

from backend.models.sku import OrientationType, ShapeDesign, ProductSegment, StrategicFlag

PRODUCT_TEMPLATES = {

    # =============================================================
    # CATEGORY 1 — TOOTHPASTE (10 SKUs)
    # =============================================================
    "Toothpaste": [
        {
            "id": f"TP-{i}",
            "brand": "FreshGlow",
            "subbrand": "MintShield",
            "variant": f"{50 + i*10}g",
            "segment": ProductSegment.CORE,

            # physical
            "width_mm": 35,
            "height_mm": 180,
            "depth_mm": 35,

            # UI exaggeration
            "visual_width_mm": 50,
            "visual_height_mm": 200,
            "visual_depth_mm": 40,

            # UI color
            "display_color": "#4BA3F2",
            "shape_design": ShapeDesign.RECT,

            # business
            "daily_sales_velocity": 8 + i,
            "margin_per_unit": 12 + i,
            "strategic_flag": StrategicFlag.CORE,

            # packing
            "units_per_facing_front": 1,
            "units_per_facing_side": 3,
            "allowed_orientations": [OrientationType.FRONT, OrientationType.SIDE],

            # optional
            "case_pack_units": 12,
            "target_dos": 5,
            "dos_floor": 2,
        }
        for i in range(1, 11)
    ],

    # =============================================================
    # CATEGORY 2 — BISCUITS (10 SKUs)
    # =============================================================
    "Biscuits": [
        {
            "id": f"BC-{i}",
            "brand": "CrunchMaster",
            "subbrand": "ButterBite",
            "variant": f"{100 + i*20}g Pack",
            "segment": ProductSegment.ECON,

            # physical
            "width_mm": 120,
            "height_mm": 70,
            "depth_mm": 40,

            # UI exaggeration
            "visual_width_mm": 150,
            "visual_height_mm": 90,
            "visual_depth_mm": 55,

            "display_color": "#DDA45E",
            "shape_design": ShapeDesign.POUCH,

            # business
            "daily_sales_velocity": 20 + i,
            "margin_per_unit": 5 + i,
            "strategic_flag": StrategicFlag.SUPPORT,

            # packing
            "units_per_facing_front": 1,
            "units_per_facing_side": 4,
            "allowed_orientations": [OrientationType.FRONT, OrientationType.SIDE],

            # optional
            "case_pack_units": 24,
            "target_dos": 4,
            "dos_floor": 1,
        }
        for i in range(1, 11)
    ],

    # =============================================================
    # CATEGORY 3 — BODY LOTION (10 SKUs)
    # =============================================================
    "Lotion": [
        {
            "id": f"LT-{i}",
            "brand": "SkinSoft",
            "subbrand": "HydraCare",
            "variant": f"{100 + i*50}ml",
            "segment": ProductSegment.PREMIUM,

            # physical
            "width_mm": 60,
            "height_mm": 180,
            "depth_mm": 45,

            # UI exaggeration
            "visual_width_mm": 80,
            "visual_height_mm": 210,
            "visual_depth_mm": 55,

            "display_color": "#FFCCDD",
            "shape_design": ShapeDesign.CYL,

            # business
            "daily_sales_velocity": 6 + i,
            "margin_per_unit": 18 + i,
            "strategic_flag": StrategicFlag.HERO if i % 3 == 0 else StrategicFlag.CORE,
            "strategy_lift": 1.15 if i % 3 == 0 else 1.0,

            # packing
            "units_per_facing_front": 1,
            "units_per_facing_side": 2,
            "allowed_orientations": [OrientationType.FRONT],

            # optional
            "case_pack_units": 6,
            "target_dos": 7,
            "dos_floor": 3,
        }
        for i in range(1, 11)
    ]
}
