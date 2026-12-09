from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .place import Place, PlaceDict


class SearchForPositionResult(SdkBaseModel):
    place: Place = Field(alias="Place")
    distance: float = Field(alias="Distance")
    """The distance in meters of a great-circle arc between the query position and the result. A great-circle arc is the
    shortest path on a sphere, in this case the Earth. This returns the shortest distance between two locations."""

    place_id: Optional[str] = Field(default=UNSET, alias="PlaceId")
    """The unique identifier of the place. You can use this with the GetPlace operation to find the place again later.
    For SearchPlaceIndexForPosition operations, the PlaceId is returned only by place indexes that use HERE or Grab as a
    data provider."""


class SearchForPositionResultDict(TypedDict):
    place: PlaceDict
    distance: float
    place_id: NotRequired[str]
