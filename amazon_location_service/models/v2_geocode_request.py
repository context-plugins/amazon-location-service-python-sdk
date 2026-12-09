from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_feature_v2_geocode_request import AdditionalFeatureV2GeocodeRequestOrStr
from .enums.address_names_mode import AddressNamesModeOrStr
from .enums.address_translation import AddressTranslationOrStr
from .enums.intended_use_v2_geocode_request import IntendedUseV2GeocodeRequestOrStr
from .enums.postal_code_mode import PostalCodeModeOrStr
from .geocode_filter import GeocodeFilter, GeocodeFilterDict
from .geocode_query_components import GeocodeQueryComponents, GeocodeQueryComponentsDict


class V2GeocodeRequest(SdkBaseModel):
    query_text: Optional[str] = Field(default=UNSET, alias="QueryText")
    """The free-form text query to match addresses against. This is usually a partially typed address from an end user
    in an address box or form."""

    query_components: Optional[GeocodeQueryComponents] = Field(default=UNSET, alias="QueryComponents")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of results returned in a single call. Default value: 20"""

    bias_position: Optional[list[float]] = Field(default=UNSET, alias="BiasPosition")
    """The position, in longitude and latitude, that the results should be close to. Typically, place results returned
    are ranked higher the closer they are to this position. Stored in [lng, lat] and in the WGS 84 format."""

    filter: Optional[GeocodeFilter] = Field(default=UNSET, alias="Filter")
    additional_features: Optional[list[AdditionalFeatureV2GeocodeRequestOrStr]] = Field(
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

    intended_use: Optional[IntendedUseV2GeocodeRequestOrStr] = Field(default=UNSET, alias="IntendedUse")
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. When storing Geocode responses,
    you must set this field to Storage to comply with the terms of service. These requests will be charged at a higher
    rate. Please review the user agreement and service pricing structure to determine the correct setting for your use
    case."""

    postal_code_mode: Optional[PostalCodeModeOrStr] = Field(default=UNSET, alias="PostalCodeMode")
    """The PostalCodeMode affects how postal code results are returned. If a postal code spans multiple localities and
    this value is empty, partial district or locality information may be returned under a single postal code result
    entry. If it's populated with the value EnumerateSpannedLocalities, all cities in that postal code are returned. If
    it's populated with the value EnumerateSpannedDistricts, all combinations of the postal code with the corresponding
    district and city names are returned."""

    address_translations: Optional[list[AddressTranslationOrStr]] = Field(default=UNSET, alias="AddressTranslations")
    """Specifies which address components to include translations for. Translations include all name variants and
    alternative names for the requested fields in all available languages. Valid values are District, Locality, Region,
    and SubRegion."""

    address_names_mode: Optional[AddressNamesModeOrStr] = Field(default=UNSET, alias="AddressNamesMode")
    """Specifies how address names are returned. If not set, the service returns normalized (official) names by default.
    When set to Matched, address names in the response are based on the input query rather than official names. When set
    to Administrative, the service returns the official administrative names for address components. Administrative
    currently applies only to addresses in the United States."""


class V2GeocodeRequestDict(TypedDict):
    query_text: NotRequired[str]
    query_components: NotRequired[GeocodeQueryComponentsDict]
    max_results: NotRequired[int]
    bias_position: NotRequired[list[float]]
    filter: NotRequired[GeocodeFilterDict]
    additional_features: NotRequired[list[AdditionalFeatureV2GeocodeRequestOrStr]]
    language: NotRequired[str]
    political_view: NotRequired[str]
    intended_use: NotRequired[IntendedUseV2GeocodeRequestOrStr]
    postal_code_mode: NotRequired[PostalCodeModeOrStr]
    address_translations: NotRequired[list[AddressTranslationOrStr]]
    address_names_mode: NotRequired[AddressNamesModeOrStr]
