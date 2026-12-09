from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .country_highlights import CountryHighlights, CountryHighlightsDict
from .highlight import Highlight, HighlightDict
from .region_highlights import RegionHighlights, RegionHighlightsDict
from .sub_region_highlights import SubRegionHighlights, SubRegionHighlightsDict


class AutocompleteAddressHighlights(SdkBaseModel):
    label: Optional[list[Highlight]] = Field(default=UNSET, alias="Label")
    """Indicates the starting and ending indexes for result items where they are identified to match the input query.
    This should be used to provide emphasis to output display to make selecting the correct result from a list easier
    for end users."""

    country: Optional[CountryHighlights] = Field(default=UNSET, alias="Country")
    region: Optional[RegionHighlights] = Field(default=UNSET, alias="Region")
    sub_region: Optional[SubRegionHighlights] = Field(default=UNSET, alias="SubRegion")
    locality: Optional[list[Highlight]] = Field(default=UNSET, alias="Locality")
    """The city or locality results should be present in. Example: Vancouver."""

    district: Optional[list[Highlight]] = Field(default=UNSET, alias="District")
    """The district or division of a city the results should be present in."""

    sub_district: Optional[list[Highlight]] = Field(default=UNSET, alias="SubDistrict")
    """Indicates the starting and ending index of the title in the text query that match the found title."""

    street: Optional[list[Highlight]] = Field(default=UNSET, alias="Street")
    """The name of the street results should be present in."""

    block: Optional[list[Highlight]] = Field(default=UNSET, alias="Block")
    """Name of the block. Example: Sunny Mansion 203 block: 2 Chome"""

    sub_block: Optional[list[Highlight]] = Field(default=UNSET, alias="SubBlock")
    """Name of sub-block. Example: Sunny Mansion 203 sub-block: 4"""

    intersection: Optional[list[list[Highlight]]] = Field(default=UNSET, alias="Intersection")
    """Name of the streets in the intersection. For example: e.g. ["Friedrichstraße","Unter den Linden"]"""

    postal_code: Optional[list[Highlight]] = Field(default=UNSET, alias="PostalCode")
    """An alphanumeric string included in a postal address to facilitate mail sorting, such as post code, postcode, or
    ZIP code for which the result should possess."""

    address_number: Optional[list[Highlight]] = Field(default=UNSET, alias="AddressNumber")
    """The house number or address results should have."""

    building: Optional[list[Highlight]] = Field(default=UNSET, alias="Building")
    """The name of the building at the address."""


class AutocompleteAddressHighlightsDict(TypedDict):
    label: NotRequired[list[HighlightDict]]
    country: NotRequired[CountryHighlightsDict]
    region: NotRequired[RegionHighlightsDict]
    sub_region: NotRequired[SubRegionHighlightsDict]
    locality: NotRequired[list[HighlightDict]]
    district: NotRequired[list[HighlightDict]]
    sub_district: NotRequired[list[HighlightDict]]
    street: NotRequired[list[HighlightDict]]
    block: NotRequired[list[HighlightDict]]
    sub_block: NotRequired[list[HighlightDict]]
    intersection: NotRequired[list[list[HighlightDict]]]
    postal_code: NotRequired[list[HighlightDict]]
    address_number: NotRequired[list[HighlightDict]]
    building: NotRequired[list[HighlightDict]]
