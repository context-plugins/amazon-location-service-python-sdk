from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .isoline_avoidance_area import IsolineAvoidanceArea, IsolineAvoidanceAreaDict
from .isoline_avoidance_zone_category import IsolineAvoidanceZoneCategory, IsolineAvoidanceZoneCategoryDict


class IsolineAvoidanceOptions(SdkBaseModel):
    areas: Optional[list[IsolineAvoidanceArea]] = Field(default=UNSET, alias="Areas")
    """Specifies geographic areas to avoid where possible. Routes may still pass through these areas if no reasonable
    alternative exists."""

    car_shuttle_trains: Optional[bool] = Field(default=UNSET, alias="CarShuttleTrains")
    """Indicates a preference to avoid car shuttle trains (auto trains) where possible. These may still be included if
    no reasonable alternative route exists."""

    controlled_access_highways: Optional[bool] = Field(default=UNSET, alias="ControlledAccessHighways")
    """Indicates a preference to avoid controlled-access highways (such as interstate highways or motorways) where
    possible. If a viable route cannot be calculated using only local roads, controlled-access highways may still be
    included."""

    dirt_roads: Optional[bool] = Field(default=UNSET, alias="DirtRoads")
    """Indicates a preference to avoid unpaved or dirt roads where possible. Routes may still include dirt roads if no
    reasonable paved alternative exists."""

    ferries: Optional[bool] = Field(default=UNSET, alias="Ferries")
    """Indicates a preference to avoid ferries where possible. If a viable route cannot be calculated without using
    ferries, they may still be included."""

    seasonal_closure: Optional[bool] = Field(default=UNSET, alias="SeasonalClosure")
    """Indicates a preference to avoid roads that may be subject to seasonal closures where possible. These roads may
    still be included if no reasonable year-round alternative exists."""

    toll_roads: Optional[bool] = Field(default=UNSET, alias="TollRoads")
    """Indicates a preference to avoid toll roads where possible. If a viable route cannot be calculated without using
    toll roads, they may still be included."""

    toll_transponders: Optional[bool] = Field(default=UNSET, alias="TollTransponders")
    """Indicates a preference to avoid roads that require electronic toll collection transponders where possible. These
    roads may still be included if no viable alternative route exists."""

    truck_road_types: Optional[list[str]] = Field(default=UNSET, alias="TruckRoadTypes")
    """For truck travel modes, indicates specific road classification types in Sweden ( BK1 through BK4) and Mexico (A2,
    A4, B2, B4, C, D, ET2, ET4) to avoid where possible. These road types may still be used if no reasonable alternative
    exists. There are currently no other supported values as of 26th April 2024."""

    tunnels: Optional[bool] = Field(default=UNSET, alias="Tunnels")
    """Indicates a preference to avoid tunnels where possible. If a viable route cannot be calculated without using
    tunnels, they may still be included."""

    u_turns: Optional[bool] = Field(default=UNSET, alias="UTurns")
    """Indicates a preference to avoid U-turns where possible. U-turns may still be included if necessary to reach
    certain areas or when no reasonable alternative exists."""

    zone_categories: Optional[list[IsolineAvoidanceZoneCategory]] = Field(default=UNSET, alias="ZoneCategories")
    """Indicates types of regulated zones (such as congestion pricing or environmental zones) to avoid where possible.
    Routes may still pass through these zones if no reasonable alternative exists."""


class IsolineAvoidanceOptionsDict(TypedDict):
    areas: NotRequired[list[IsolineAvoidanceAreaDict]]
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
    zone_categories: NotRequired[list[IsolineAvoidanceZoneCategoryDict]]
