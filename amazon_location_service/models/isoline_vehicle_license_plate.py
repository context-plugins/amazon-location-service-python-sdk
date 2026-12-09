from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsolineVehicleLicensePlate(SdkBaseModel):
    last_character: Optional[str] = Field(default=UNSET, alias="LastCharacter")
    """The last character of the vehicle's license plate. Used to determine road access restrictions in regions with
    license plate-based traffic management systems."""


class IsolineVehicleLicensePlateDict(TypedDict):
    last_character: NotRequired[str]
