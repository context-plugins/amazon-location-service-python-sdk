from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_pass_through_waypoint import RoutePassThroughWaypoint, RoutePassThroughWaypointDict
from .route_toll import RouteToll, RouteTollDict
from .route_toll_system import RouteTollSystem, RouteTollSystemDict
from .route_vehicle_after_travel_step import RouteVehicleAfterTravelStep, RouteVehicleAfterTravelStepDict
from .route_vehicle_arrival import RouteVehicleArrival, RouteVehicleArrivalDict
from .route_vehicle_departure import RouteVehicleDeparture, RouteVehicleDepartureDict
from .route_vehicle_incident import RouteVehicleIncident, RouteVehicleIncidentDict
from .route_vehicle_notice import RouteVehicleNotice, RouteVehicleNoticeDict
from .route_vehicle_span import RouteVehicleSpan, RouteVehicleSpanDict
from .route_vehicle_summary import RouteVehicleSummary, RouteVehicleSummaryDict
from .route_vehicle_travel_step import RouteVehicleTravelStep, RouteVehicleTravelStepDict
from .route_zone import RouteZone, RouteZoneDict


class RouteVehicleLegDetails(SdkBaseModel):
    after_travel_steps: list[RouteVehicleAfterTravelStep] = Field(alias="AfterTravelSteps")
    """Steps of a leg that must be performed after the travel portion of the leg."""

    arrival: RouteVehicleArrival = Field(alias="Arrival")
    departure: RouteVehicleDeparture = Field(alias="Departure")
    incidents: list[RouteVehicleIncident] = Field(alias="Incidents")
    """Incidents corresponding to this leg of the route. Not supported in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""

    notices: list[RouteVehicleNotice] = Field(alias="Notices")
    """Notices are additional information returned that indicate issues that occurred during route calculation. Not
    supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    pass_through_waypoints: list[RoutePassThroughWaypoint] = Field(alias="PassThroughWaypoints")
    """Waypoints that were passed through during the leg. This includes the waypoints that were configured with the
    PassThrough option."""

    spans: list[RouteVehicleSpan] = Field(alias="Spans")
    """Spans that were computed for the requested SpanAdditionalFeatures. Not supported in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers."""

    summary: Optional[RouteVehicleSummary] = Field(default=UNSET, alias="Summary")
    tolls: list[RouteToll] = Field(alias="Tolls")
    """Toll related options. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    toll_systems: list[RouteTollSystem] = Field(alias="TollSystems")
    """Toll systems are authorities that collect payments for the toll. Not supported in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers."""

    travel_steps: list[RouteVehicleTravelStep] = Field(alias="TravelSteps")
    """Steps of a leg that must be performed before the travel portion of the leg."""

    truck_road_types: list[str] = Field(alias="TruckRoadTypes")
    """Truck road type identifiers. BK1 through BK4 apply only to Sweden. A2,A4,B2,B4,C,D,ET2,ET4 apply only to Mexico.
    Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. There are currently no other
    supported values as of 26th April 2024."""

    zones: list[RouteZone] = Field(alias="Zones")
    """Zones corresponding to this leg of the route. Not supported in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""


class RouteVehicleLegDetailsDict(TypedDict):
    after_travel_steps: list[RouteVehicleAfterTravelStepDict]
    arrival: RouteVehicleArrivalDict
    departure: RouteVehicleDepartureDict
    incidents: list[RouteVehicleIncidentDict]
    notices: list[RouteVehicleNoticeDict]
    pass_through_waypoints: list[RoutePassThroughWaypointDict]
    spans: list[RouteVehicleSpanDict]
    summary: NotRequired[RouteVehicleSummaryDict]
    tolls: list[RouteTollDict]
    toll_systems: list[RouteTollSystemDict]
    travel_steps: list[RouteVehicleTravelStepDict]
    truck_road_types: list[str]
    zones: list[RouteZoneDict]
