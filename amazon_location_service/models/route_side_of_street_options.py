from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.use_with_amazon_location_service_routes_api import UseWithAmazonLocationServiceRoutesApiOrStr


class RouteSideOfStreetOptions(SdkBaseModel):
    position: list[float] = Field(alias="Position")
    """Position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    use_with: Optional[UseWithAmazonLocationServiceRoutesApiOrStr] = Field(default=UNSET, alias="UseWith")
    """Strategy that defines when the side of street position should be used. Default value: DividedStreetOnly"""


class RouteSideOfStreetOptionsDict(TypedDict):
    position: list[float]
    use_with: NotRequired[UseWithAmazonLocationServiceRoutesApiOrStr]
