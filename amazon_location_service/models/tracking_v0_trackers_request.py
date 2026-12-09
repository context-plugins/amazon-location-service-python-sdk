from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrackingV0TrackersRequest(SdkBaseModel):
    tracker_name: str = Field(alias="TrackerName")
    """The name for the tracker resource. Requirements: Contain only alphanumeric characters (A-Z, a-z, 0-9) , hyphens
    (-), periods (.), and underscores (_). Must be a unique tracker resource name. No spaces allowed. For example,
    ExampleTracker."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """A key identifier for an Amazon Web Services KMS customer managed key. Enter a key ID, key ARN, alias name, or
    alias ARN."""

    pricing_plan_data_source: Optional[str] = Field(default=UNSET, alias="PricingPlanDataSource")
    """This parameter is no longer used."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description for the tracker resource."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Applies one or more tags to the tracker resource. A tag is a key-value pair helps manage, identify, search, and
    filter your resources by labelling them. Format: "key" : "value" Restrictions: Maximum 50 tags per resource Each
    resource tag must be unique with a maximum of one value. Maximum key length: 128 Unicode characters in UTF-8 Maximum
    value length: 256 Unicode characters in UTF-8 Can use alphanumeric characters (A–Z, a–z, 0–9), and the following
    characters: + - = . _ : / @. Cannot use "aws:" as a prefix for a key."""

    position_filtering: Optional[str] = Field(default=UNSET, alias="PositionFiltering")
    """Specifies the position filtering for the tracker resource. Valid values: TimeBased - Location updates are
    evaluated against linked geofence collections, but not every location update is stored. If your update frequency is
    more often than 30 seconds, only one update per 30 seconds is stored for each unique device ID. DistanceBased - If
    the device has moved less than 30 m (98.4 ft), location updates are ignored. Location updates within this area are
    neither evaluated against linked geofence collections, nor stored. This helps control costs by reducing the number
    of geofence evaluations and histo"""

    event_bridge_enabled: Optional[bool] = Field(default=UNSET, alias="EventBridgeEnabled")
    """Whether to enable position UPDATE events from this tracker to be sent to EventBridge. You do not need enable this
    feature to get ENTER and EXIT events for geofences with this tracker. Those events are always sent to
    EventBridge."""

    kms_key_enable_geospatial_queries: Optional[bool] = Field(default=UNSET, alias="KmsKeyEnableGeospatialQueries")
    """Enables GeospatialQueries for a tracker that uses a Amazon Web Services KMS customer managed key. This parameter
    is only used if you are using a KMS customer managed key. If you wish to encrypt your data using your own KMS
    customer managed key, then the Bounding Polygon Queries feature will be disabled by default. This is because by
    using this feature, a representation of your device positions will not be encrypted using the your KMS managed key.
    The exact device position, however; is still encrypted using your managed key. You can choose to opt-in to the
    Bounding Polygon Quseries feature. Thi"""


class TrackingV0TrackersRequestDict(TypedDict):
    tracker_name: str
    pricing_plan: NotRequired[str]
    kms_key_id: NotRequired[str]
    pricing_plan_data_source: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    position_filtering: NotRequired[str]
    event_bridge_enabled: NotRequired[bool]
    kms_key_enable_geospatial_queries: NotRequired[bool]
