from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_feature_time_zone import AdditionalFeatureTimeZoneOrStr
from .enums.intended_use_v2_search_nearby_request import IntendedUseV2SearchNearbyRequestOrStr
from .search_nearby_filter import SearchNearbyFilter, SearchNearbyFilterDict


class V2SearchNearbyRequest(SdkBaseModel):
    query_position: list[float] = Field(alias="QueryPosition")
    """The position in World Geodetic System (WGS 84) format: [longitude, latitude] for which you are querying nearby
    results for. Results closer to the position will be ranked higher then results further away from the position"""

    query_radius: Optional[int] = Field(default=UNSET, alias="QueryRadius")
    """The maximum distance in meters from the QueryPosition from which a result will be returned. The fields QueryText,
    and QueryID are mutually exclusive."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of results returned in a single call. Default value: 20"""

    filter: Optional[SearchNearbyFilter] = Field(default=UNSET, alias="Filter")
    additional_features: Optional[list[AdditionalFeatureTimeZoneOrStr]] = Field(
        default=UNSET, alias="AdditionalFeatures"
    )
    """A list of optional additional parameters, such as time zone, that can be requested for each result."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result
    in the requested language, data will be returned in the default language for the entry."""

    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country."""

    intended_use: Optional[IntendedUseV2SearchNearbyRequestOrStr] = Field(default=UNSET, alias="IntendedUse")
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. When storing SearchNearby
    responses, you must set this field to Storage to comply with the terms of service. These requests will be charged at
    a higher rate. Please review the user agreement and service pricing structure to determine the correct setting for
    your use case."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page."""


class V2SearchNearbyRequestDict(TypedDict):
    query_position: list[float]
    query_radius: NotRequired[int]
    max_results: NotRequired[int]
    filter: NotRequired[SearchNearbyFilterDict]
    additional_features: NotRequired[list[AdditionalFeatureTimeZoneOrStr]]
    language: NotRequired[str]
    political_view: NotRequired[str]
    intended_use: NotRequired[IntendedUseV2SearchNearbyRequestOrStr]
    next_token: NotRequired[str]
