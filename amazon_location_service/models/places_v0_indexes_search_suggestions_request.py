from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlacesV0IndexesSearchSuggestionsRequest(SdkBaseModel):
    text: str = Field(alias="Text")
    """The free-form partial text to use to generate place suggestions. For example, eiffel tow."""

    bias_position: Optional[list[float]] = Field(default=UNSET, alias="BiasPosition")
    """An optional parameter that indicates a preference for place suggestions that are closer to a specified position.
    If provided, this parameter must contain a pair of numbers. The first number represents the X coordinate, or
    longitude; the second number represents the Y coordinate, or latitude. For example, [-123.1174, 49.2847] represents
    the position with longitude -123.1174 and latitude 49.2847. BiasPosition and FilterBBox are mutually exclusive.
    Specifying both options results in an error."""

    filter_b_box: Optional[list[float]] = Field(default=UNSET, alias="FilterBBox")
    """An optional parameter that limits the search results by returning only suggestions within a specified bounding
    box. If provided, this parameter must contain a total of four consecutive numbers in two pairs. The first pair of
    numbers represents the X and Y coordinates (longitude and latitude, respectively) of the southwest corner of the
    bounding box; the second pair of numbers represents the X and Y coordinates (longitude and latitude, respectively)
    of the northeast corner of the bounding box. For example, [-12.7935, -37.4835, -12.0684, -36.9542] represents a
    bounding box where the southwest co"""

    filter_countries: Optional[list[str]] = Field(default=UNSET, alias="FilterCountries")
    """An optional parameter that limits the search results by returning only suggestions within the provided list of
    countries. Use the ISO 3166 3-digit country code. For example, Australia uses three upper-case characters: AUS."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional parameter. The maximum number of results returned per request. The default: 5"""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """The preferred language used to return results. The value must be a valid BCP 47 language tag, for example, en for
    English. This setting affects the languages used in the results. If no language is specified, or not supported for a
    particular result, the partner automatically chooses a language for the result. For an example, we'll use the Greek
    language. You search for Athens, Gr to get suggestions with the language parameter set to en. The results found will
    most likely be returned as Athens, Greece. If you set the language parameter to el, for Greek, then the result found
    will more likely be"""

    filter_categories: Optional[list[str]] = Field(default=UNSET, alias="FilterCategories")
    """A list of one or more Amazon Location categories to filter the returned places. If you include more than one
    category, the results will include results that match any of the categories listed. For more information about using
    categories, including a list of Amazon Location categories, see Categories and filtering, in the Amazon Location
    Service developer guide."""


class PlacesV0IndexesSearchSuggestionsRequestDict(TypedDict):
    text: str
    bias_position: NotRequired[list[float]]
    filter_b_box: NotRequired[list[float]]
    filter_countries: NotRequired[list[str]]
    max_results: NotRequired[int]
    language: NotRequired[str]
    filter_categories: NotRequired[list[str]]
