from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_location_service_routes_api import TypeAmazonLocationServiceRoutesApiOrStr


class RouteFerryTravelStep(SdkBaseModel):
    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """Distance of the step."""

    duration: int = Field(alias="Duration")
    """Duration of the step. Unit: seconds"""

    geometry_offset: Optional[int] = Field(default=UNSET, alias="GeometryOffset")
    """Offset in the leg geometry corresponding to the start of this step."""

    instruction: Optional[str] = Field(default=UNSET, alias="Instruction")
    """Brief description of the step in the requested language. Only available when the TravelStepType is Default."""

    type_: TypeAmazonLocationServiceRoutesApiOrStr = Field(alias="Type")
    """Type of the step."""


class RouteFerryTravelStepDict(TypedDict):
    distance: NotRequired[int]
    duration: int
    geometry_offset: NotRequired[int]
    instruction: NotRequired[str]
    type_: TypeAmazonLocationServiceRoutesApiOrStr
