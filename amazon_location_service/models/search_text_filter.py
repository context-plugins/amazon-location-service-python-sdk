from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_circle import FilterCircle, FilterCircleDict


class SearchTextFilter(SdkBaseModel):
    bounding_box: Optional[list[float]] = Field(default=UNSET, alias="BoundingBox")
    """The bounding box enclosing the geometric shape (area or line) that an individual result covers. The bounding box
    formed is defined as a set 4 coordinates: [{westward lng}, {southern lat}, {eastward lng}, {northern lat}]"""

    circle: Optional[FilterCircle] = Field(default=UNSET, alias="Circle")
    include_countries: Optional[list[str]] = Field(default=UNSET, alias="IncludeCountries")
    """A list of countries that all results must be in. Countries are represented by either their alpha-2 or alpha-3
    character codes."""


class SearchTextFilterDict(TypedDict):
    bounding_box: NotRequired[list[float]]
    circle: NotRequired[FilterCircleDict]
    include_countries: NotRequired[list[str]]
