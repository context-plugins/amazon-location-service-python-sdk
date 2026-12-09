from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .place import Place, PlaceDict


class SearchForTextResult(SdkBaseModel):
    place: Place = Field(alias="Place")
    distance: Optional[float] = Field(default=UNSET, alias="Distance")
    """The distance in meters of a great-circle arc between the bias position specified and the result. Distance will be
    returned only if a bias position was specified in the query. A great-circle arc is the shortest path on a sphere, in
    this case the Earth. This returns the shortest distance between two locations."""

    relevance: Optional[float] = Field(default=UNSET, alias="Relevance")
    """The relative confidence in the match for a result among the results returned. For example, if more fields for an
    address match (including house number, street, city, country/region, and postal code), the relevance score is closer
    to 1. Returned only when the partner selected is Esri or Grab."""

    place_id: Optional[str] = Field(default=UNSET, alias="PlaceId")
    """The unique identifier of the place. You can use this with the GetPlace operation to find the place again later.
    For SearchPlaceIndexForText operations, the PlaceId is returned only by place indexes that use HERE or Grab as a
    data provider."""


class SearchForTextResultDict(TypedDict):
    place: PlaceDict
    distance: NotRequired[float]
    relevance: NotRequired[float]
    place_id: NotRequired[str]
