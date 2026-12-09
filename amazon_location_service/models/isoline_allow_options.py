from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsolineAllowOptions(SdkBaseModel):
    hot: Optional[bool] = Field(default=UNSET, alias="Hot")
    """When true, allows the use of HOT (high-occupancy toll) lanes, which may affect travel times and reachable areas.
    Default value: false"""

    hov: Optional[bool] = Field(default=UNSET, alias="Hov")
    """When true, allows the use of HOV (high-occupancy vehicle) lanes, which may affect travel times and reachable
    areas. Default value: false"""


class IsolineAllowOptionsDict(TypedDict):
    hot: NotRequired[bool]
    hov: NotRequired[bool]
