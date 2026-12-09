from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_place_type_reverse_geocode_filter import IncludePlaceTypeReverseGeocodeFilterOrStr


class ReverseGeocodeFilter(SdkBaseModel):
    include_place_types: Optional[list[IncludePlaceTypeReverseGeocodeFilterOrStr]] = Field(
        default=UNSET, alias="IncludePlaceTypes"
    )
    """The included place types. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only Street
    and PointAddress values."""


class ReverseGeocodeFilterDict(TypedDict):
    include_place_types: NotRequired[list[IncludePlaceTypeReverseGeocodeFilterOrStr]]
