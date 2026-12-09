from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict
from .autocomplete_highlights import AutocompleteHighlights, AutocompleteHighlightsDict
from .enums.place_type import PlaceTypeOrStr


class AutocompleteResultItem(SdkBaseModel):
    place_id: str = Field(alias="PlaceId")
    """The PlaceId of the place associated with this result. This can be used to look up additional details about the
    result via GetPlace."""

    place_type: PlaceTypeOrStr = Field(alias="PlaceType")
    """PlaceType describes the type of result entry returned."""

    title: str = Field(alias="Title")
    """A formatted string for display when presenting this result to an end user."""

    address: Optional[Address] = Field(default=UNSET, alias="Address")
    distance: Optional[int] = Field(default=UNSET, alias="Distance")
    """The distance in meters between the center of the search area and this result. Useful to evaluate how far away
    from the original bias position the result is."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result
    in the requested language, data will be returned in the default language for the entry."""

    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country."""

    highlights: Optional[AutocompleteHighlights] = Field(default=UNSET, alias="Highlights")
    estimated_point_address: Optional[bool] = Field(default=UNSET, alias="EstimatedPointAddress")
    """If true, indicates that the coordinates of the position and access points of the point address are estimated."""


class AutocompleteResultItemDict(TypedDict):
    place_id: str
    place_type: PlaceTypeOrStr
    title: str
    address: NotRequired[AddressDict]
    distance: NotRequired[int]
    language: NotRequired[str]
    political_view: NotRequired[str]
    highlights: NotRequired[AutocompleteHighlightsDict]
    estimated_point_address: NotRequired[bool]
