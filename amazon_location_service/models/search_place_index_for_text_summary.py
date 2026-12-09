from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchPlaceIndexForTextSummary(SdkBaseModel):
    text: str = Field(alias="Text")
    """The search text specified in the request."""

    bias_position: Optional[list[float]] = Field(default=UNSET, alias="BiasPosition")
    """Contains the coordinates for the optional bias position specified in the request. This parameter contains a pair
    of numbers. The first number represents the X coordinate, or longitude; the second number represents the Y
    coordinate, or latitude. For example, [-123.1174, 49.2847] represents the position with longitude -123.1174 and
    latitude 49.2847."""

    filter_b_box: Optional[list[float]] = Field(default=UNSET, alias="FilterBBox")
    """Contains the coordinates for the optional bounding box specified in the request."""

    filter_countries: Optional[list[str]] = Field(default=UNSET, alias="FilterCountries")
    """Contains the optional country filter specified in the request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Contains the optional result count limit specified in the request."""

    result_b_box: Optional[list[float]] = Field(default=UNSET, alias="ResultBBox")
    """The bounding box that fully contains all search results. If you specified the optional FilterBBox parameter in
    the request, ResultBBox is contained within FilterBBox."""

    data_source: str = Field(alias="DataSource")
    """The geospatial data provider attached to the place index resource specified in the request. Values can be one of
    the following: Esri Grab Here For more information about data providers, see Amazon Location Service data
    providers."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """The preferred language used to return results. Matches the language in the request. The value is a valid BCP 47
    language tag, for example, en for English."""

    filter_categories: Optional[list[str]] = Field(default=UNSET, alias="FilterCategories")
    """The optional category filter specified in the request."""


class SearchPlaceIndexForTextSummaryDict(TypedDict):
    text: str
    bias_position: NotRequired[list[float]]
    filter_b_box: NotRequired[list[float]]
    filter_countries: NotRequired[list[str]]
    max_results: NotRequired[int]
    result_b_box: NotRequired[list[float]]
    data_source: str
    language: NotRequired[str]
    filter_categories: NotRequired[list[str]]
