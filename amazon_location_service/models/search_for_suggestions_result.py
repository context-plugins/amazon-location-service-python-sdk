from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchForSuggestionsResult(SdkBaseModel):
    text: str = Field(alias="Text")
    """The text of the place suggestion, typically formatted as an address string."""

    place_id: Optional[str] = Field(default=UNSET, alias="PlaceId")
    """The unique identifier of the Place. You can use this with the GetPlace operation to find the place again later,
    or to get full information for the Place. The GetPlace request must use the same PlaceIndex resource as the
    SearchPlaceIndexForSuggestions that generated the Place ID. For SearchPlaceIndexForSuggestions operations, the
    PlaceId is returned by place indexes that use Esri, Grab, or HERE as data providers."""

    categories: Optional[list[str]] = Field(default=UNSET, alias="Categories")
    """The Amazon Location categories that describe the Place. For more information about using categories, including a
    list of Amazon Location categories, see Categories and filtering, in the Amazon Location Service developer guide."""

    supplemental_categories: Optional[list[str]] = Field(default=UNSET, alias="SupplementalCategories")
    """Categories from the data provider that describe the Place that are not mapped to any Amazon Location
    categories."""


class SearchForSuggestionsResultDict(TypedDict):
    text: str
    place_id: NotRequired[str]
    categories: NotRequired[list[str]]
    supplemental_categories: NotRequired[list[str]]
