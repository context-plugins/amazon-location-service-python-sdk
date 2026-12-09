from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutesV0CalculatorsRequest(SdkBaseModel):
    calculator_name: str = Field(alias="CalculatorName")
    """The name of the route calculator resource. Requirements: Can use alphanumeric characters (A–Z, a–z, 0–9) ,
    hyphens (-), periods (.), and underscores (_). Must be a unique Route calculator resource name. No spaces allowed.
    For example, ExampleRouteCalculator."""

    data_source: str = Field(alias="DataSource")
    """Specifies the data provider of traffic and road network data. This field is case-sensitive. Enter the valid
    values as shown. For example, entering HERE returns an error. Valid values include: Esri – For additional
    information about Esri's coverage in your region of interest, see Esri details on street networks and traffic
    coverage. Route calculators that use Esri as a data source only calculate routes that are shorter than 400 km. Grab
    – Grab provides routing functionality for Southeast Asia. For additional information about GrabMaps' coverage, see
    GrabMaps countries and areas covered. Here –"""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The optional description for the route calculator resource."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Applies one or more tags to the route calculator resource. A tag is a key-value pair helps manage, identify,
    search, and filter your resources by labelling them. For example: { "tag1" : "value1", "tag2" : "value2"} Format:
    "key" : "value" Restrictions: Maximum 50 tags per resource Each resource tag must be unique with a maximum of one
    value. Maximum key length: 128 Unicode characters in UTF-8 Maximum value length: 256 Unicode characters in UTF-8 Can
    use alphanumeric characters (A–Z, a–z, 0–9), and the following characters: + - = . _ : / @. Cannot use "aws:" as a
    prefix for a key."""


class RoutesV0CalculatorsRequestDict(TypedDict):
    calculator_name: str
    data_source: str
    pricing_plan: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
