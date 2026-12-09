from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TruckDimensions(SdkBaseModel):
    length: Optional[float] = Field(default=UNSET, alias="Length")
    """The length of the truck. For example, 15.5. For routes calculated with a HERE resource, this value must be
    between 0 and 300 meters."""

    height: Optional[float] = Field(default=UNSET, alias="Height")
    """The height of the truck. For example, 4.5. For routes calculated with a HERE resource, this value must be between
    0 and 50 meters."""

    width: Optional[float] = Field(default=UNSET, alias="Width")
    """The width of the truck. For example, 4.5. For routes calculated with a HERE resource, this value must be between
    0 and 50 meters."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """Specifies the unit of measurement for the truck dimensions. Default Value: Meters"""


class TruckDimensionsDict(TypedDict):
    length: NotRequired[float]
    height: NotRequired[float]
    width: NotRequired[float]
    unit: NotRequired[str]
