from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .calculate_route_car_mode_options import CalculateRouteCarModeOptions, CalculateRouteCarModeOptionsDict
from .calculate_route_truck_mode_options import CalculateRouteTruckModeOptions, CalculateRouteTruckModeOptionsDict


class RoutesV0CalculatorsCalculateRouteMatrixRequest(SdkBaseModel):
    departure_positions: list[list[float]] = Field(alias="DeparturePositions")
    """The list of departure (origin) positions for the route matrix. An array of points, each of which is itself a
    2-value array defined in WGS 84 format: [longitude, latitude]. For example, [-123.115, 49.285]. Depending on the
    data provider selected in the route calculator resource there may be additional restrictions on the inputs you can
    choose. See Position restrictions in the Amazon Location Service Developer Guide. For route calculators that use
    Esri as the data provider, if you specify a departure that's not located on a road, Amazon Location moves the
    position to the nearest road. The snappe"""

    destination_positions: list[list[float]] = Field(alias="DestinationPositions")
    """The list of destination positions for the route matrix. An array of points, each of which is itself a 2-value
    array defined in WGS 84 format: [longitude, latitude]. For example, [-122.339, 47.615] Depending on the data
    provider selected in the route calculator resource there may be additional restrictions on the inputs you can
    choose. See Position restrictions in the Amazon Location Service Developer Guide. For route calculators that use
    Esri as the data provider, if you specify a destination that's not located on a road, Amazon Location moves the
    position to the nearest road. The snapped valu"""

    travel_mode: Optional[str] = Field(default=UNSET, alias="TravelMode")
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. The TravelMode you specify also determines how you specify route preferences: If traveling by Car use
    the CarModeOptions parameter. If traveling by Truck use the TruckModeOptions parameter. Bicycle or Motorcycle are
    only valid when using Grab as a data provider, and only within Southeast Asia. Truck is not available for Grab. For
    more information about using Grab as a data provider, see GrabMaps in the Amazon Location Service Developer Guide.
    Default Value: Car"""

    departure_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DepartureTime")
    """Specifies the desired time of departure. Uses the given time to calculate the route matrix. You can't set both
    DepartureTime and DepartNow. If neither is set, the best time of day to travel with the best traffic conditions is
    used to calculate the route matrix. Setting a departure time in the past returns a 400 ValidationException error. In
    ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ. For example, 2020–07-2T12:15:20.000Z+01:00"""

    depart_now: Optional[bool] = Field(default=UNSET, alias="DepartNow")
    """Sets the time of departure as the current time. Uses the current time to calculate the route matrix. You can't
    set both DepartureTime and DepartNow. If neither is set, the best time of day to travel with the best traffic
    conditions is used to calculate the route matrix. Default Value: false Valid Values: false | true"""

    distance_unit: Optional[str] = Field(default=UNSET, alias="DistanceUnit")
    """Set the unit system to specify the distance. Default Value: Kilometers"""

    car_mode_options: Optional[CalculateRouteCarModeOptions] = Field(default=UNSET, alias="CarModeOptions")
    truck_mode_options: Optional[CalculateRouteTruckModeOptions] = Field(default=UNSET, alias="TruckModeOptions")


class RoutesV0CalculatorsCalculateRouteMatrixRequestDict(TypedDict):
    departure_positions: list[list[float]]
    destination_positions: list[list[float]]
    travel_mode: NotRequired[str]
    departure_time: NotRequired[RFC3339DateTime]
    depart_now: NotRequired[bool]
    distance_unit: NotRequired[str]
    car_mode_options: NotRequired[CalculateRouteCarModeOptionsDict]
    truck_mode_options: NotRequired[CalculateRouteTruckModeOptionsDict]
