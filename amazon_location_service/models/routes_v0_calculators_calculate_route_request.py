from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .calculate_route_car_mode_options import CalculateRouteCarModeOptions, CalculateRouteCarModeOptionsDict
from .calculate_route_truck_mode_options import CalculateRouteTruckModeOptions, CalculateRouteTruckModeOptionsDict


class RoutesV0CalculatorsCalculateRouteRequest(SdkBaseModel):
    departure_position: list[float] = Field(alias="DeparturePosition")
    """The start position for the route. Defined in World Geodetic System (WGS 84) format: [longitude, latitude]. For
    example, [-123.115, 49.285] If you specify a departure that's not located on a road, Amazon Location moves the
    position to the nearest road. If Esri is the provider for your route calculator, specifying a route that is longer
    than 400 km returns a 400 RoutesValidationException error. Valid Values: [-180 to 180,-90 to 90]"""

    destination_position: list[float] = Field(alias="DestinationPosition")
    """The finish position for the route. Defined in World Geodetic System (WGS 84) format: [longitude, latitude]. For
    example, [-122.339, 47.615] If you specify a destination that's not located on a road, Amazon Location moves the
    position to the nearest road. Valid Values: [-180 to 180,-90 to 90]"""

    waypoint_positions: Optional[list[list[float]]] = Field(default=UNSET, alias="WaypointPositions")
    """Specifies an ordered list of up to 23 intermediate positions to include along a route between the departure
    position and destination position. For example, from the DeparturePosition [-123.115, 49.285], the route follows the
    order that the waypoint positions are given [[-122.757, 49.0021],[-122.349, 47.620]] If you specify a waypoint
    position that's not located on a road, Amazon Location moves the position to the nearest road. Specifying more than
    23 waypoints returns a 400 ValidationException error. If Esri is the provider for your route calculator, specifying
    a route that is longer than 400"""

    travel_mode: Optional[str] = Field(default=UNSET, alias="TravelMode")
    """Specifies the mode of transport when calculating a route. Used in estimating the speed of travel and road
    compatibility. You can choose Car, Truck, Walking, Bicycle or Motorcycle as options for the TravelMode. Bicycle and
    Motorcycle are only valid when using Grab as a data provider, and only within Southeast Asia. Truck is not available
    for Grab. For more details on the using Grab for routing, including areas of coverage, see GrabMaps in the Amazon
    Location Service Developer Guide. The TravelMode you specify also determines how you specify route preferences: If
    traveling by Car use the CarMode"""

    departure_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DepartureTime")
    """Specifies the desired time of departure. Uses the given time to calculate the route. Otherwise, the best time of
    day to travel with the best traffic conditions is used to calculate the route. In ISO 8601 format:
    YYYY-MM-DDThh:mm:ss.sssZ. For example, 2020–07-2T12:15:20.000Z+01:00"""

    depart_now: Optional[bool] = Field(default=UNSET, alias="DepartNow")
    """Sets the time of departure as the current time. Uses the current time to calculate a route. Otherwise, the best
    time of day to travel with the best traffic conditions is used to calculate the route. Default Value: false Valid
    Values: false | true"""

    distance_unit: Optional[str] = Field(default=UNSET, alias="DistanceUnit")
    """Set the unit system to specify the distance. Default Value: Kilometers"""

    include_leg_geometry: Optional[bool] = Field(default=UNSET, alias="IncludeLegGeometry")
    """Set to include the geometry details in the result for each path between a pair of positions. Default Value: false
    Valid Values: false | true"""

    car_mode_options: Optional[CalculateRouteCarModeOptions] = Field(default=UNSET, alias="CarModeOptions")
    truck_mode_options: Optional[CalculateRouteTruckModeOptions] = Field(default=UNSET, alias="TruckModeOptions")
    arrival_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ArrivalTime")
    """Specifies the desired time of arrival. Uses the given time to calculate the route. Otherwise, the best time of
    day to travel with the best traffic conditions is used to calculate the route. ArrivalTime is not supported Esri."""

    optimize_for: Optional[str] = Field(default=UNSET, alias="OptimizeFor")
    """Specifies the distance to optimize for when calculating a route."""


class RoutesV0CalculatorsCalculateRouteRequestDict(TypedDict):
    departure_position: list[float]
    destination_position: list[float]
    waypoint_positions: NotRequired[list[list[float]]]
    travel_mode: NotRequired[str]
    departure_time: NotRequired[RFC3339DateTime]
    depart_now: NotRequired[bool]
    distance_unit: NotRequired[str]
    include_leg_geometry: NotRequired[bool]
    car_mode_options: NotRequired[CalculateRouteCarModeOptionsDict]
    truck_mode_options: NotRequired[CalculateRouteTruckModeOptionsDict]
    arrival_time: NotRequired[RFC3339DateTime]
    optimize_for: NotRequired[str]
