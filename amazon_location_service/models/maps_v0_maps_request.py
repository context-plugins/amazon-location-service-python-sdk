from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .map_configuration import MapConfiguration, MapConfigurationDict


class MapsV0MapsRequest(SdkBaseModel):
    map_name: str = Field(alias="MapName")
    """The name for the map resource. Requirements: Must contain only alphanumeric characters (A–Z, a–z, 0–9), hyphens
    (-), periods (.), and underscores (_). Must be a unique map resource name. No spaces allowed. For example,
    ExampleMap."""

    configuration: MapConfiguration = Field(alias="Configuration")
    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description for the map resource."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Applies one or more tags to the map resource. A tag is a key-value pair helps manage, identify, search, and
    filter your resources by labelling them. Format: "key" : "value" Restrictions: Maximum 50 tags per resource Each
    resource tag must be unique with a maximum of one value. Maximum key length: 128 Unicode characters in UTF-8 Maximum
    value length: 256 Unicode characters in UTF-8 Can use alphanumeric characters (A–Z, a–z, 0–9), and the following
    characters: + - = . _ : / @. Cannot use "aws:" as a prefix for a key."""


class MapsV0MapsRequestDict(TypedDict):
    map_name: str
    configuration: MapConfigurationDict
    pricing_plan: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
