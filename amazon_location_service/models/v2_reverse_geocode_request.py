from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_feature_v2_reverse_geocode_request import AdditionalFeatureV2ReverseGeocodeRequestOrStr
from .enums.address_names_mode_v2_reverse_geocode_request import AddressNamesModeV2ReverseGeocodeRequestOrStr
from .enums.intended_use_v2_reverse_geocode_request import IntendedUseV2ReverseGeocodeRequestOrStr
from .reverse_geocode_filter import ReverseGeocodeFilter, ReverseGeocodeFilterDict


class V2ReverseGeocodeRequest(SdkBaseModel):
    query_position: list[float] = Field(alias="QueryPosition")
    """The position in World Geodetic System (WGS 84) format: [longitude, latitude] for which you are querying nearby
    results for. Results closer to the position will be ranked higher then results further away from the position"""

    query_radius: Optional[int] = Field(default=UNSET, alias="QueryRadius")
    """The maximum distance in meters from the QueryPosition from which a result will be returned. For GrabMaps
    customers, ap-southeast-1 and ap-southeast-5 regions support only up to a maximum value of 100,000."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of results returned in a single call. Default value: 1"""

    filter: Optional[ReverseGeocodeFilter] = Field(default=UNSET, alias="Filter")
    additional_features: Optional[list[AdditionalFeatureV2ReverseGeocodeRequestOrStr]] = Field(
        default=UNSET, alias="AdditionalFeatures"
    )
    """A list of optional additional parameters, such as time zone that can be requested for each result. For GrabMaps
    customers, ap-southeast-1 and ap-southeast-5 regions support only the TimeZone value."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result
    in the requested language, data will be returned in the default language for the entry. For GrabMaps customers,
    ap-southeast-1 and ap-southeast-5 regions support only the following codes: en, id, km, lo, ms, my, pt, th, tl, vi,
    zh"""

    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    intended_use: Optional[IntendedUseV2ReverseGeocodeRequestOrStr] = Field(default=UNSET, alias="IntendedUse")
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    When storing ReverseGeocode responses, you must set this field to Storage to comply with the terms of service. These
    requests will be charged at a higher rate. Please review the user agreement and service pricing structure to
    determine the correct setting for your use case."""

    heading: Optional[float] = Field(default=UNSET, alias="Heading")
    """The heading in degrees from true north in a navigation context. The heading is measured as the angle clockwise
    from the North direction. Example: North is 0 degrees, East is 90 degrees, South is 180 degrees, and West is 270
    degrees."""

    address_names_mode: Optional[AddressNamesModeV2ReverseGeocodeRequestOrStr] = Field(
        default=UNSET, alias="AddressNamesMode"
    )
    """Specifies how address names are returned. When set to Administrative, the service returns the official
    administrative names for address components. Administrative currently applies only to addresses in the United
    States."""


class V2ReverseGeocodeRequestDict(TypedDict):
    query_position: list[float]
    query_radius: NotRequired[int]
    max_results: NotRequired[int]
    filter: NotRequired[ReverseGeocodeFilterDict]
    additional_features: NotRequired[list[AdditionalFeatureV2ReverseGeocodeRequestOrStr]]
    language: NotRequired[str]
    political_view: NotRequired[str]
    intended_use: NotRequired[IntendedUseV2ReverseGeocodeRequestOrStr]
    heading: NotRequired[float]
    address_names_mode: NotRequired[AddressNamesModeV2ReverseGeocodeRequestOrStr]
