from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeTrackerResponse(SdkBaseModel):
    tracker_name: str = Field(alias="TrackerName")
    """The name of the tracker resource."""

    tracker_arn: str = Field(alias="TrackerArn")
    """The Amazon Resource Name (ARN) for the tracker resource. Used when you need to specify a resource across all
    Amazon Web Services. Format example: arn:aws:geo:region:account-id:tracker/ExampleTracker"""

    description: str = Field(alias="Description")
    """The optional description for the tracker resource."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """Always returns RequestBasedUsage."""

    pricing_plan_data_source: Optional[str] = Field(default=UNSET, alias="PricingPlanDataSource")
    """No longer used. Always returns an empty string."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the tracker resource."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the tracker resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the tracker resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """A key identifier for an Amazon Web Services KMS customer managed key assigned to the Amazon Location resource."""

    position_filtering: Optional[str] = Field(default=UNSET, alias="PositionFiltering")
    """The position filtering method of the tracker resource."""

    event_bridge_enabled: Optional[bool] = Field(default=UNSET, alias="EventBridgeEnabled")
    """Whether UPDATE events from this tracker in EventBridge are enabled. If set to true these events will be sent to
    EventBridge."""

    kms_key_enable_geospatial_queries: Optional[bool] = Field(default=UNSET, alias="KmsKeyEnableGeospatialQueries")
    """Enables GeospatialQueries for a tracker that uses a Amazon Web Services KMS customer managed key. This parameter
    is only used if you are using a KMS customer managed key. If you wish to encrypt your data using your own KMS
    customer managed key, then the Bounding Polygon Queries feature will be disabled by default. This is because by
    using this feature, a representation of your device positions will not be encrypted using the your KMS managed key.
    The exact device position, however; is still encrypted using your managed key. You can choose to opt-in to the
    Bounding Polygon Quseries feature. Thi"""


class DescribeTrackerResponseDict(TypedDict):
    tracker_name: str
    tracker_arn: str
    description: str
    pricing_plan: NotRequired[str]
    pricing_plan_data_source: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
    kms_key_id: NotRequired[str]
    position_filtering: NotRequired[str]
    event_bridge_enabled: NotRequired[bool]
    kms_key_enable_geospatial_queries: NotRequired[bool]
