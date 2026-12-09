from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .autocomplete_filter import AutocompleteFilter, AutocompleteFilterDict
from .enums.additional_feature_v2_autocomplete_request import AdditionalFeatureV2AutocompleteRequestOrStr
from .enums.intended_use import IntendedUseOrStr
from .enums.postal_code_mode import PostalCodeModeOrStr


class V2AutocompleteRequest(SdkBaseModel):
    query_text: str = Field(alias="QueryText")
    """The free-form text query to match addresses against. This is usually a partially typed address from an end user
    in an address box or form. The fields QueryText, and QueryID are mutually exclusive."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of results returned in a single call. Default value: 5"""

    bias_position: Optional[list[float]] = Field(default=UNSET, alias="BiasPosition")
    """The position in longitude and latitude that the results should be close to. Typically, place results returned are
    ranked higher the closer they are to this position. Stored in [lng, lat] and in the WGS 84 format. The fields
    BiasPosition, FilterBoundingBox, and FilterCircle are mutually exclusive."""

    filter: Optional[AutocompleteFilter] = Field(default=UNSET, alias="Filter")
    postal_code_mode: Optional[PostalCodeModeOrStr] = Field(default=UNSET, alias="PostalCodeMode")
    """The PostalCodeMode affects how postal code results are returned. If a postal code spans multiple localities and
    this value is empty, partial district or locality information may be returned under a single postal code result
    entry. If it's populated with the value EnumerateSpannedLocalities, all cities in that postal code are returned. If
    it's populated with the value EnumerateSpannedDistricts, all combinations of the postal code with the corresponding
    district and city names are returned."""

    additional_features: Optional[list[AdditionalFeatureV2AutocompleteRequestOrStr]] = Field(
        default=UNSET, alias="AdditionalFeatures"
    )
    """A list of optional additional parameters that can be requested for each result."""

    language: Optional[str] = Field(default=UNSET, alias="Language")
    """A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result
    in the requested language, data will be returned in the default language for the entry."""

    political_view: Optional[str] = Field(default=UNSET, alias="PoliticalView")
    """The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the
    results of the request to represent unresolved territorial claims through the point of view of the specified
    country. The following political views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice
    Field and Tierra Del Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands EGY: Egypt's
    view on Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi Triangle MAR: Morocco's view
    on Western Sahara RUS: Russia's vi"""

    intended_use: Optional[IntendedUseOrStr] = Field(default=UNSET, alias="IntendedUse")
    """Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored).
    Currently, Autocomplete does not support storage of results."""


class V2AutocompleteRequestDict(TypedDict):
    query_text: str
    max_results: NotRequired[int]
    bias_position: NotRequired[list[float]]
    filter: NotRequired[AutocompleteFilterDict]
    postal_code_mode: NotRequired[PostalCodeModeOrStr]
    additional_features: NotRequired[list[AdditionalFeatureV2AutocompleteRequestOrStr]]
    language: NotRequired[str]
    political_view: NotRequired[str]
    intended_use: NotRequired[IntendedUseOrStr]
