from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_point import AccessPoint, AccessPointDict
from .address import Address, AddressDict
from .enums.place_type_variant_ugwiod import PlaceTypeVariantUgwiodOrStr


class RelatedPlace(SdkBaseModel):
    place_id: str = Field(alias="PlaceId")
    """The PlaceId of the place result."""

    place_type: PlaceTypeVariantUgwiodOrStr = Field(alias="PlaceType")
    """A PlaceType is a category that the result place must belong to."""

    title: str = Field(alias="Title")
    """The localized display name of this result item based on request parameter language."""

    address: Optional[Address] = Field(default=UNSET, alias="Address")
    position: Optional[list[float]] = Field(default=UNSET, alias="Position")
    """The position in World Geodetic System (WGS 84) format: [longitude, latitude]."""

    access_points: Optional[list[AccessPoint]] = Field(default=UNSET, alias="AccessPoints")
    """Position of the access point in World Geodetic System (WGS 84) format: [longitude, latitude]."""


class RelatedPlaceDict(TypedDict):
    place_id: str
    place_type: PlaceTypeVariantUgwiodOrStr
    title: str
    address: NotRequired[AddressDict]
    position: NotRequired[list[float]]
    access_points: NotRequired[list[AccessPointDict]]
