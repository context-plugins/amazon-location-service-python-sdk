from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.effect import EffectOrStr
from .enums.type_route_transit_incident import TypeRouteTransitIncidentOrStr


class RouteTransitIncident(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human readable description of the incident."""

    effect: EffectOrStr = Field(alias="Effect")
    """The effect of the incident on the transit service."""

    end_time: Optional[str] = Field(default=UNSET, alias="EndTime")
    """The end time of the incident."""

    start_time: Optional[str] = Field(default=UNSET, alias="StartTime")
    """The start time of the incident."""

    type_: TypeRouteTransitIncidentOrStr = Field(alias="Type")
    """Type of the incident."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """URL to the original incident published at the agency website."""


class RouteTransitIncidentDict(TypedDict):
    description: NotRequired[str]
    effect: EffectOrStr
    end_time: NotRequired[str]
    start_time: NotRequired[str]
    type_: TypeRouteTransitIncidentOrStr
    url: NotRequired[str]
