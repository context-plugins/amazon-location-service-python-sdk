from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeGeofenceCollectionResponse(SdkBaseModel):
    collection_name: str = Field(alias="CollectionName")
    """The name of the geofence collection."""

    collection_arn: str = Field(alias="CollectionArn")
    """The Amazon Resource Name (ARN) for the geofence collection resource. Used when you need to specify a resource
    across all Amazon Web Services. Format example:
    arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollection"""

    description: str = Field(alias="Description")
    """The optional description for the geofence collection."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. Always returns RequestBasedUsage."""

    pricing_plan_data_source: Optional[str] = Field(default=UNSET, alias="PricingPlanDataSource")
    """No longer used. Always returns an empty string."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """A key identifier for an Amazon Web Services KMS customer managed key assigned to the Amazon Location resource"""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Displays the key, value pairs of tags associated with this resource."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the geofence resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the geofence collection was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""

    geofence_count: Optional[int] = Field(default=UNSET, alias="GeofenceCount")
    """The number of geofences in the geofence collection."""


class DescribeGeofenceCollectionResponseDict(TypedDict):
    collection_name: str
    collection_arn: str
    description: str
    pricing_plan: NotRequired[str]
    pricing_plan_data_source: NotRequired[str]
    kms_key_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
    geofence_count: NotRequired[int]
