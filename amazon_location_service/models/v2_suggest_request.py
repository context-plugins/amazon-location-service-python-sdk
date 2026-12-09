from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_feature_v2_suggest_request import AdditionalFeatureV2SuggestRequestOrStr
from .enums.intended_use_v2_suggest_request import IntendedUseV2SuggestRequestOrStr
from .enums.travel_mode_car import TravelModeCarOrStr
from .suggest_filter import SuggestFilter, SuggestFilterDict


class V2SuggestRequest(SdkBaseModel):
    query_text: str = Field(alias="QueryText")
    """The free-form text query to match addresses against. This is usually a partially typed address from an end user
    in an address box or form. The fields QueryText and QueryID are mutually exclusive."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of results returned in a single call. Default value: 20"""

    max_query_refinements: Optional[int] = Field(default=UNSET, alias="MaxQueryRefinements")
    """Maximum number of query terms to be returned for use with a search text query. Not supported in ap-southeast-1
    and ap-southeast-5 regions for GrabMaps customers."""

    bias_position: Optional[list[float]] = Field(default=UNSET, alias="BiasPosition")
    """The position, in longitude and latitude, that the results should be close to. Typically, place results returned
    are ranked higher the closer they are to this position. Stored in [lng, lat] and in the WGS 84 format. The fields
    BiasPosition, FilterBoundingBox, and FilterCircle are mutually exclusive."""

    filter: Optional[SuggestFilter] = Field(default=UNSET, alias="Filter")
    additional_features: Optional[list[AdditionalFeatureV2SuggestRequestOrStr]] = Field(
        default=UNSET, alias="AdditionalFeatures"
    )
    """A list of optional additional parameters, such as time zone, that can be requested for each result. For GrabMaps
    customers, ap-southeast-1 and ap-southeast-5 regions support only the Core and TimeZone values."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result
    in the requested language, data will be returned in the default language for the entry. For GrabMaps customers,
    ap-southeast-1 and ap-southeast-5 regions support only the following codes: en, id, km, lo, ms, my, pt, th, tl, vi,
    zh"""

    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    intended_use: Optional[IntendedUseV2SuggestRequestOrStr] = Field(default=UNSET, alias="IntendedUse")
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    Currently, Suggest does not support storage of results."""

    travel_mode: Optional[TravelModeCarOrStr] = Field(default=UNSET, alias="TravelMode")
    """Indicates the mode of mobility used by the end user. This is used to improve the relevance of search results.
    Valid values are Car, Scooter, and Truck."""


class V2SuggestRequestDict(TypedDict):
    query_text: str
    max_results: NotRequired[int]
    max_query_refinements: NotRequired[int]
    bias_position: NotRequired[list[float]]
    filter: NotRequired[SuggestFilterDict]
    additional_features: NotRequired[list[AdditionalFeatureV2SuggestRequestOrStr]]
    language: NotRequired[str]
    political_view: NotRequired[str]
    intended_use: NotRequired[IntendedUseV2SuggestRequestOrStr]
    travel_mode: NotRequired[TravelModeCarOrStr]
