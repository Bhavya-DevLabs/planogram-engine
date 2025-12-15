from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator, model_validator

# --- Enums ---

class OrientationType(str, Enum):
    FRONT = "Front"
    SIDE = "Side"
    FLAT = "Flat"

class ProductSegment(str, Enum):
    PREMIUM = "Premium"
    CORE_PLUS = "Core+"
    CORE = "Core"
    ECON = "Econ"
    KIDS = "Kids"
    BULK = "Bulk"
    SAVER = "Saver"
    TAIL = "Tail"

class StrategicFlag(str, Enum):
    NEW = "New"
    HERO = "Hero"
    CORE = "Core"
    SUPPORT = "Support"
    DEPRIORITIZED = "Deprioritized"

class ShapeDesign(str, Enum):
    RECT = "rectangular"
    CYL = "cylindrical"
    POUCH = "pouch"


class SKU(BaseModel):
    """
    Represents a single Stock Keeping Unit with strictly validated 
    physical, business, and supply chain attributes.
    Ref: Spec v2.1
    """
    id: str = Field(..., description="Unique identifier for the SKU")
    brand: str
    subbrand: Optional[str] = None
    variant: Optional[str] = None
    segment: ProductSegment
    debug_label: Optional[str] = Field(None, description="Tracer for optimizer logs")

    width_mm: float = Field(..., gt=0)
    height_mm: float = Field(..., gt=0)
    depth_mm: float = Field(..., gt=0)

    display_color: Optional[str] = Field(None)
    shape_design: ShapeDesign = ShapeDesign.RECT

    visual_width_mm: int = Field(...)
    visual_height_mm: int = Field(...)
    visual_depth_mm: int = Field(...)

    daily_sales_velocity: float = Field(..., ge=0)
    anchored_velocity: Optional[float] = Field(None, ge=0)
    velocity_stability_flag: bool = False
    margin_per_unit: float = Field(...)
    strategy_lift: float = Field(1.0, ge=0.0)
    strategic_flag: StrategicFlag = StrategicFlag.CORE

    units_per_facing_front: int = Field(..., gt=0)
    units_per_facing_side: int = Field(..., gt=0)
    case_pack_units: Optional[int] = Field(None, gt=0)
    target_dos: Optional[float] = Field(None, ge=0)
    dos_floor: Optional[float] = Field(None, ge=0)

    must_stock: bool = False
    allowed_orientations: List[OrientationType] = Field(
        default_factory=lambda: [OrientationType.FRONT]
    )
    min_front_facings: int = Field(0, ge=0)
    max_side_share: float = Field(0.0, ge=0.0, le=1.0)

    heavy_pack: bool = False
    bulk_pack: bool = False

    class Config:
        validate_assignment = True


    @field_validator('allowed_orientations')
    @classmethod
    def check_orientations_not_empty(cls, v):
        if not v:
            raise ValueError("SKU must have at least one allowed orientation")
        return v


    @model_validator(mode='after')
    def validate_orientation_rules(self):
        if OrientationType.FLAT in self.allowed_orientations:
            if self.height_mm < self.width_mm:
                raise ValueError(
                    f"SKU {self.id}: Flat orientation requires height >= width"
                )
        return self


    @model_validator(mode='after')
    def validate_heavy_bulk_rotation(self):
        if self.heavy_pack and any(
            o in self.allowed_orientations for o in [OrientationType.SIDE, OrientationType.FLAT]
        ):
            raise ValueError(
                f"SKU {self.id}: heavy_pack cannot rotate to Side/Flat"
            )

        if self.bulk_pack and OrientationType.FLAT in self.allowed_orientations:
            raise ValueError(
                f"SKU {self.id}: bulk_pack cannot use Flat orientation"
            )
        return self


    @model_validator(mode='after')
    def validate_units_per_facing_front(self):
        if self.units_per_facing_front < 1:
            raise ValueError("units_per_facing_front must be ≥ 1")

        max_capacity = 3
        if self.units_per_facing_front > max_capacity:
            raise ValueError(
                f"SKU {self.id}: units_per_facing_front exceeds realistic capacity ({max_capacity})"
            )
        return self


    @model_validator(mode='after')
    def validate_units_per_facing_side(self):
        if OrientationType.SIDE in self.allowed_orientations:
            if not (1 <= self.units_per_facing_side <= 10):
                raise ValueError(
                    f"SKU {self.id}: units_per_facing_side must be between 1–10"
                )
        return self


    @model_validator(mode='after')
    def validate_min_facings_case_pack(self):
        if self.case_pack_units is not None and self.min_front_facings > self.case_pack_units:
            raise ValueError(
                f"SKU {self.id}: min_front_facings cannot exceed case_pack_units"
            )
        return self


    @model_validator(mode='after')
    def validate_facing_rules(self):
        if self.max_side_share > 0 and OrientationType.SIDE not in self.allowed_orientations:
            raise ValueError(
                "max_side_share requires Side orientation to be allowed"
            )
        return self


    @model_validator(mode='after')
    def validate_must_stock(self):
        if self.must_stock and self.units_per_facing_front <= 0:
            raise ValueError("must_stock SKUs require valid facings")
        return self


    @model_validator(mode='after')
    def validate_strategy_lift(self):
        if self.strategic_flag == StrategicFlag.HERO and self.strategy_lift < 1.1:
            raise ValueError("HERO SKUs need strategy_lift >= 1.1")
        return self


    @model_validator(mode='after')
    def validate_dos_logic(self):
        if self.target_dos is not None and self.case_pack_units is None:
            raise ValueError("target_dos requires case_pack_units")
        return self


    @model_validator(mode='after')
    def bake_effective_velocity(self):
        if self.anchored_velocity is None:
            object.__setattr__(self, "anchored_velocity", self.daily_sales_velocity)
        return self


# ---------------------------------------------------------
# CALLBACK: VALIDATE PRODUCT TEMPLATES
# ---------------------------------------------------------
if __name__ == "__main__":
    import os
    import sys

    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

    try:
        from backend.app.fixtures.product_templates import PRODUCT_TEMPLATES
        print("✅ Successfully imported PRODUCT_TEMPLATES.")

        valid_skus = []
        errors = []

        print("--- Validating Product Templates ---")
        for category, items in PRODUCT_TEMPLATES.items():
            for item_data in items:
                try:
                    sku = SKU(**item_data)
                    valid_skus.append(sku)
                except Exception as e:
                    errors.append(f"❌ SKU {item_data.get('id', 'Unknown')}: {e}")

        if errors:
            print("\nErrors Found:")
            for err in errors:
                print(err)
        else:
            print(f"\n✨ All {len(valid_skus)} SKUs validated successfully.")

    except Exception as e:
        print(f"⚠️ Failed to import product templates: {e}")
