from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geocode_parsed_query_address_components import (
    GeocodeParsedQueryAddressComponents,
    GeocodeParsedQueryAddressComponentsDict,
)
from .parsed_query_component import ParsedQueryComponent, ParsedQueryComponentDict


class GeocodeParsedQuery(SdkBaseModel):
    title: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="Title")
    """The localized display name of this result item based on request parameter language."""

    address: Optional[GeocodeParsedQueryAddressComponents] = Field(default=UNSET, alias="Address")


class GeocodeParsedQueryDict(TypedDict):
    title: NotRequired[list[ParsedQueryComponentDict]]
    address: NotRequired[GeocodeParsedQueryAddressComponentsDict]
