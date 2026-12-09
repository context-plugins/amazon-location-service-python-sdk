from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrackingV0TrackersRequestUpdateTracker(SdkBaseModel):
    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    pricing_plan_data_source: Optional[str] = Field(default=UNSET, alias="PricingPlanDataSource")
    """This parameter is no longer used."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Updates the description for the tracker resource."""

    position_filtering: Optional[str] = Field(default=UNSET, alias="PositionFiltering")
    """Updates the position filtering for the tracker resource. Valid values: TimeBased - Location updates are evaluated
    against linked geofence collections, but not every location update is stored. If your update frequency is more often
    than 30 seconds, only one update per 30 seconds is stored for each unique device ID. DistanceBased - If the device
    has moved less than 30 m (98.4 ft), location updates are ignored. Location updates within this distance are neither
    evaluated against linked geofence collections, nor stored. This helps control costs by reducing the number of
    geofence evaluations and his"""

    event_bridge_enabled: Optional[bool] = Field(default=UNSET, alias="EventBridgeEnabled")
    """Whether to enable position UPDATE events from this tracker to be sent to EventBridge. You do not need enable this
    feature to get ENTER and EXIT events for geofences with this tracker. Those events are always sent to
    EventBridge."""

    kms_key_enable_geospatial_queries: Optional[bool] = Field(default=UNSET, alias="KmsKeyEnableGeospatialQueries")
    """Enables GeospatialQueries for a tracker that uses a Amazon Web Services KMS customer managed key. This parameter
    is only used if you are using a KMS customer managed key."""


class TrackingV0TrackersRequestUpdateTrackerDict(TypedDict):
    pricing_plan: NotRequired[str]
    pricing_plan_data_source: NotRequired[str]
    description: NotRequired[str]
    position_filtering: NotRequired[str]
    event_bridge_enabled: NotRequired[bool]
    kms_key_enable_geospatial_queries: NotRequired[bool]
