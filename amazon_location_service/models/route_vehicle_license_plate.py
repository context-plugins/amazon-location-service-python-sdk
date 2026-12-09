from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteVehicleLicensePlate(SdkBaseModel):
    last_character: Optional[str] = Field(default=UNSET, alias="LastCharacter")
    """The last character of the License Plate."""


class RouteVehicleLicensePlateDict(TypedDict):
    last_character: NotRequired[str]
