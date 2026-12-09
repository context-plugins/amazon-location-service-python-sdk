from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ForecastedEvent(SdkBaseModel):
    event_id: str = Field(alias="EventId")
    """The forecasted event identifier."""

    geofence_id: str = Field(alias="GeofenceId")
    """The geofence identifier pertaining to the forecasted event."""

    is_device_in_geofence: bool = Field(alias="IsDeviceInGeofence")
    """Indicates if the device is located within the geofence."""

    nearest_distance: float = Field(alias="NearestDistance")
    """The closest distance from the device's position to the geofence."""

    event_type: str = Field(alias="EventType")
    """The event type, forecasting three states for which a device can be in relative to a geofence: ENTER: If a device
    is outside of a geofence, but would breach the fence if the device is moving at its current speed within time
    horizon window. EXIT: If a device is inside of a geofence, but would breach the fence if the device is moving at its
    current speed within time horizon window. IDLE: If a device is inside of a geofence, and the device is not
    moving."""

    forecasted_breach_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ForecastedBreachTime")
    """The forecasted time the device will breach the geofence in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""

    geofence_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="GeofenceProperties")
    """The geofence properties."""


class ForecastedEventDict(TypedDict):
    event_id: str
    geofence_id: str
    is_device_in_geofence: bool
    nearest_distance: float
    event_type: str
    forecasted_breach_time: NotRequired[RFC3339DateTime]
    geofence_properties: NotRequired[dict[str, str]]
