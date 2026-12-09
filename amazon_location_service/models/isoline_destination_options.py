from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .isoline_matching_options import IsolineMatchingOptions, IsolineMatchingOptionsDict
from .isoline_side_of_street_options import IsolineSideOfStreetOptions, IsolineSideOfStreetOptionsDict


class IsolineDestinationOptions(SdkBaseModel):
    avoid_actions_for_distance: Optional[int] = Field(default=UNSET, alias="AvoidActionsForDistance")
    """The distance in meters from the destination point within which certain routing actions (such as U-turns or left
    turns across traffic) are restricted. This helps generate more practical routes by avoiding potentially dangerous
    maneuvers near the endpoint."""

    heading: Optional[float] = Field(default=UNSET, alias="Heading")
    """The initial direction of travel in degrees (0-360, where 0 is north). This can affect which road segments are
    considered accessible from the starting point."""

    matching: Optional[IsolineMatchingOptions] = Field(default=UNSET, alias="Matching")
    side_of_street: Optional[IsolineSideOfStreetOptions] = Field(default=UNSET, alias="SideOfStreet")


class IsolineDestinationOptionsDict(TypedDict):
    avoid_actions_for_distance: NotRequired[int]
    heading: NotRequired[float]
    matching: NotRequired[IsolineMatchingOptionsDict]
    side_of_street: NotRequired[IsolineSideOfStreetOptionsDict]
