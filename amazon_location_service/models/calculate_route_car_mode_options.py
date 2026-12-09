from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CalculateRouteCarModeOptions(SdkBaseModel):
    avoid_ferries: Optional[bool] = Field(default=UNSET, alias="AvoidFerries")
    """Avoids ferries when calculating routes. Default Value: false Valid Values: false | true"""

    avoid_tolls: Optional[bool] = Field(default=UNSET, alias="AvoidTolls")
    """Avoids tolls when calculating routes. Default Value: false Valid Values: false | true"""


class CalculateRouteCarModeOptionsDict(TypedDict):
    avoid_ferries: NotRequired[bool]
    avoid_tolls: NotRequired[bool]
