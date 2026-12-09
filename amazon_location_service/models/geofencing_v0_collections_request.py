from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GeofencingV0CollectionsRequest(SdkBaseModel):
    collection_name: str = Field(alias="CollectionName")
    """A custom name for the geofence collection. Requirements: Contain only alphanumeric characters (A–Z, a–z, 0–9),
    hyphens (-), periods (.), and underscores (_). Must be a unique geofence collection name. No spaces allowed. For
    example, ExampleGeofenceCollection."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    pricing_plan_data_source: Optional[str] = Field(default=UNSET, alias="PricingPlanDataSource")
    """This parameter is no longer used."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description for the geofence collection."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Applies one or more tags to the geofence collection. A tag is a key-value pair helps manage, identify, search,
    and filter your resources by labelling them. Format: "key" : "value" Restrictions: Maximum 50 tags per resource Each
    resource tag must be unique with a maximum of one value. Maximum key length: 128 Unicode characters in UTF-8 Maximum
    value length: 256 Unicode characters in UTF-8 Can use alphanumeric characters (A–Z, a–z, 0–9), and the following
    characters: + - = . _ : / @. Cannot use "aws:" as a prefix for a key."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """A key identifier for an Amazon Web Services KMS customer managed key. Enter a key ID, key ARN, alias name, or
    alias ARN."""


class GeofencingV0CollectionsRequestDict(TypedDict):
    collection_name: str
    pricing_plan: NotRequired[str]
    pricing_plan_data_source: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    kms_key_id: NotRequired[str]
