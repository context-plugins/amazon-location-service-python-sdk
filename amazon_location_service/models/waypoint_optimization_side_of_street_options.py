from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.use_with_variant_hcmxpy import UseWithVariantHcmxpyOrStr


class WaypointOptimizationSideOfStreetOptions(SdkBaseModel):
    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    use_with: Optional[UseWithVariantHcmxpyOrStr] = Field(default=UNSET, alias="UseWith")
    """Strategy that defines when the side of street position should be used. AnyStreet will always use the provided
    position. Default value: DividedStreetOnly"""


class WaypointOptimizationSideOfStreetOptionsDict(TypedDict):
    position: list[float]
    use_with: NotRequired[UseWithVariantHcmxpyOrStr]
