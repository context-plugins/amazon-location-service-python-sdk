from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .forecast_geofence_events_device_state import (
    ForecastGeofenceEventsDeviceState,
    ForecastGeofenceEventsDeviceStateDict,
)


class GeofencingV0CollectionsForecastGeofenceEventsRequest(SdkBaseModel):
    device_state: ForecastGeofenceEventsDeviceState = Field(alias="DeviceState")
    time_horizon_minutes: Optional[float] = Field(default=UNSET, alias="TimeHorizonMinutes")
    """The forward-looking time window for forecasting, specified in minutes. The API only returns events that are
    predicted to occur within this time horizon. When no value is specified, this API performs a containment check. The
    containment check operation returns IDLE events for geofences where the device is currently inside of, but no other
    events."""

    distance_unit: Optional[str] = Field(default=UNSET, alias="DistanceUnit")
    """The distance unit used for the NearestDistance property returned in a forecasted event. The measurement system
    must match for DistanceUnit and SpeedUnit; if Kilometers is specified for DistanceUnit, then SpeedUnit must be
    KilometersPerHour. Default Value: Kilometers"""

    speed_unit: Optional[str] = Field(default=UNSET, alias="SpeedUnit")
    """The speed unit for the device captured by the device state. The measurement system must match for DistanceUnit
    and SpeedUnit; if Kilometers is specified for DistanceUnit, then SpeedUnit must be KilometersPerHour. Default Value:
    KilometersPerHour."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token specifying which page of results to return in the response. If no token is provided, the
    default page is the first page. Default value: null"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of resources returned in a single call. Default value: 20"""


class GeofencingV0CollectionsForecastGeofenceEventsRequestDict(TypedDict):
    device_state: ForecastGeofenceEventsDeviceStateDict
    time_horizon_minutes: NotRequired[float]
    distance_unit: NotRequired[str]
    speed_unit: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
