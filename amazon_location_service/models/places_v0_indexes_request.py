from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict


class PlacesV0IndexesRequest(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the place index resource. Requirements: Contain only alphanumeric characters (A–Z, a–z, 0–9), hyphens
    (-), periods (.), and underscores (_). Must be a unique place index resource name. No spaces allowed. For example,
    ExamplePlaceIndex."""

    data_source: str = Field(alias="DataSource")
    """Specifies the geospatial data provider for the new place index. This field is case-sensitive. Enter the valid
    values as shown. For example, entering HERE returns an error. Valid values include: Esri – For additional
    information about Esri's coverage in your region of interest, see Esri details on geocoding coverage. Grab – Grab
    provides place index functionality for Southeast Asia. For additional information about GrabMaps' coverage, see
    GrabMaps countries and areas covered. Here – For additional information about HERE Technologies' coverage in your
    region of interest, see HERE details on goec"""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The optional description for the place index resource."""

    data_source_configuration: Optional[DataSourceConfiguration] = Field(default=UNSET, alias="DataSourceConfiguration")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Applies one or more tags to the place index resource. A tag is a key-value pair that helps you manage, identify,
    search, and filter your resources. Format: "key" : "value" Restrictions: Maximum 50 tags per resource. Each tag key
    must be unique and must have exactly one associated value. Maximum key length: 128 Unicode characters in UTF-8.
    Maximum value length: 256 Unicode characters in UTF-8. Can use alphanumeric characters (A–Z, a–z, 0–9), and the
    following characters: + - = . _ : / @ Cannot use "aws:" as a prefix for a key."""


class PlacesV0IndexesRequestDict(TypedDict):
    index_name: str
    data_source: str
    pricing_plan: NotRequired[str]
    description: NotRequired[str]
    data_source_configuration: NotRequired[DataSourceConfigurationDict]
    tags: NotRequired[dict[str, str]]
