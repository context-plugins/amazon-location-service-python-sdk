from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_place_type_geocode_filter import IncludePlaceTypeGeocodeFilterOrStr


class GeocodeFilter(SdkBaseModel):
    include_countries: Optional[list[str]] = Field(default=UNSET, alias="IncludeCountries")
    """A list of countries that all results must be in. Countries are represented by either their alpha-2 or alpha-3
    character codes."""

    include_place_types: Optional[list[IncludePlaceTypeGeocodeFilterOrStr]] = Field(
        default=UNSET, alias="IncludePlaceTypes"
    )
    """The included place types."""


class GeocodeFilterDict(TypedDict):
    include_countries: NotRequired[list[str]]
    include_place_types: NotRequired[list[IncludePlaceTypeGeocodeFilterOrStr]]
