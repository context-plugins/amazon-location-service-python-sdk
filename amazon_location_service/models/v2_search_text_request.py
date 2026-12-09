from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_feature_time_zone import AdditionalFeatureTimeZoneOrStr
from .enums.intended_use_v2_search_text_request import IntendedUseV2SearchTextRequestOrStr
from .enums.travel_mode_car import TravelModeCarOrStr
from .search_text_filter import SearchTextFilter, SearchTextFilterDict


class V2SearchTextRequest(SdkBaseModel):
    query_text: Optional[str] = Field(default=UNSET, alias="QueryText")
    """The free-form text query to match addresses against. This is usually a partially typed address from an end user
    in an address box or form. Exactly one of the following fields must be set: QueryText or QueryId."""

    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The query Id returned by the suggest API. If passed in the request, the SearchText API will preform a SearchText
    query with the improved query terms for the original query made to the suggest API. Not available in ap-southeast-1
    and ap-southeast-5 regions for GrabMaps customers. Exactly one of the following fields must be set: QueryText or
    QueryId."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of results returned in a single call. Default value: 20"""

    bias_position: Optional[list[float]] = Field(default=UNSET, alias="BiasPosition")
    """The position, in longitude and latitude, that the results should be close to. Typically, place results returned
    are ranked higher the closer they are to this position. Stored in [lng, lat] and in the WGS 84 format. Exactly one
    of the following fields must be set: BiasPosition, Filter.BoundingBox, or Filter.Circle."""

    filter: Optional[SearchTextFilter] = Field(default=UNSET, alias="Filter")
    additional_features: Optional[list[AdditionalFeatureTimeZoneOrStr]] = Field(
        default=UNSET, alias="AdditionalFeatures"
    )
    """A list of optional additional parameters, such as time zone, that can be requested for each result. For GrabMaps
    customers, ap-southeast-1 and ap-southeast-5 regions support only the TimeZone value."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result
    in the requested language, data will be returned in the default language for the entry. For GrabMaps customers,
    ap-southeast-1 and ap-southeast-5 regions support only the following codes: en, id, km, lo, ms, my, pt, th, tl, vi,
    zh"""

    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    intended_use: Optional[IntendedUseV2SearchTextRequestOrStr] = Field(default=UNSET, alias="IntendedUse")
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    When storing SearchText responses, you must set this field to Storage to comply with the terms of service. These
    requests will be charged at a higher rate. Please review the user agreement and service pricing structure to
    determine the correct setting for your use case."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page."""

    travel_mode: Optional[TravelModeCarOrStr] = Field(default=UNSET, alias="TravelMode")
    """Indicates the mode of mobility used by the end user. This is used to improve the relevance of search results.
    Valid values are Car, Scooter, and Truck."""


class V2SearchTextRequestDict(TypedDict):
    query_text: NotRequired[str]
    query_id: NotRequired[str]
    max_results: NotRequired[int]
    bias_position: NotRequired[list[float]]
    filter: NotRequired[SearchTextFilterDict]
    additional_features: NotRequired[list[AdditionalFeatureTimeZoneOrStr]]
    language: NotRequired[str]
    political_view: NotRequired[str]
    intended_use: NotRequired[IntendedUseV2SearchTextRequestOrStr]
    next_token: NotRequired[str]
    travel_mode: NotRequired[TravelModeCarOrStr]
