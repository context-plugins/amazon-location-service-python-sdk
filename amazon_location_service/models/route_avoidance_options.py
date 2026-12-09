from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_avoidance_area import RouteAvoidanceArea, RouteAvoidanceAreaDict
from .route_avoidance_zone_category import RouteAvoidanceZoneCategory, RouteAvoidanceZoneCategoryDict


class RouteAvoidanceOptions(SdkBaseModel):
    areas: Optional[list[RouteAvoidanceArea]] = Field(default=UNSET, alias="Areas")
    """Areas to be avoided. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    car_shuttle_trains: Optional[bool] = Field(default=UNSET, alias="CarShuttleTrains")
    """Avoid car-shuttle-trains while calculating the route. Not supported in ap-southeast-1 and ap-southeast-5 regions
    for GrabMaps customers."""

    controlled_access_highways: Optional[bool] = Field(default=UNSET, alias="ControlledAccessHighways")
    """Avoid controlled access highways while calculating the route."""

    dirt_roads: Optional[bool] = Field(default=UNSET, alias="DirtRoads")
    """Avoid dirt roads while calculating the route. Not supported in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""

    ferries: Optional[bool] = Field(default=UNSET, alias="Ferries")
    """Avoid ferries while calculating the route."""

    seasonal_closure: Optional[bool] = Field(default=UNSET, alias="SeasonalClosure")
    """Avoid roads that have seasonal closure while calculating the route. Not supported in ap-southeast-1 and
    ap-southeast-5 regions for GrabMaps customers."""

    toll_roads: Optional[bool] = Field(default=UNSET, alias="TollRoads")
    """Avoids roads where the specified toll transponders are the only mode of payment."""

    toll_transponders: Optional[bool] = Field(default=UNSET, alias="TollTransponders")
    """Avoids roads where the specified toll transponders are the only mode of payment. Not supported in ap-southeast-1
    and ap-southeast-5 regions for GrabMaps customers."""

    truck_road_types: Optional[list[str]] = Field(default=UNSET, alias="TruckRoadTypes")
    """Truck road type identifiers. BK1 through BK4 apply only to Sweden. A2,A4,B2,B4,C,D,ET2,ET4 apply only to Mexico.
    Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. There are currently no other
    supported values as of 26th April 2024."""

    tunnels: Optional[bool] = Field(default=UNSET, alias="Tunnels")
    """Avoid tunnels while calculating the route. Not supported in ap-southeast-1 and ap-southeast-5 regions for
    GrabMaps customers."""

    u_turns: Optional[bool] = Field(default=UNSET, alias="UTurns")
    """Avoid U-turns for calculation on highways and motorways. Not supported in ap-southeast-1 and ap-southeast-5
    regions for GrabMaps customers."""

    zone_categories: Optional[list[RouteAvoidanceZoneCategory]] = Field(default=UNSET, alias="ZoneCategories")
    """Zone categories to be avoided. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
    customers."""


class RouteAvoidanceOptionsDict(TypedDict):
    areas: NotRequired[list[RouteAvoidanceAreaDict]]
    car_shuttle_trains: NotRequired[bool]
    controlled_access_highways: NotRequired[bool]
    dirt_roads: NotRequired[bool]
    ferries: NotRequired[bool]
    seasonal_closure: NotRequired[bool]
    toll_roads: NotRequired[bool]
    toll_transponders: NotRequired[bool]
    truck_road_types: NotRequired[list[str]]
    tunnels: NotRequired[bool]
    u_turns: NotRequired[bool]
    zone_categories: NotRequired[list[RouteAvoidanceZoneCategoryDict]]
