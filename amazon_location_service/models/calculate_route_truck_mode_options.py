from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .truck_dimensions import TruckDimensions, TruckDimensionsDict
from .truck_weight import TruckWeight, TruckWeightDict


class CalculateRouteTruckModeOptions(SdkBaseModel):
    avoid_ferries: Optional[bool] = Field(default=UNSET, alias="AvoidFerries")
    """Avoids ferries when calculating routes. Default Value: false Valid Values: false | true"""

    avoid_tolls: Optional[bool] = Field(default=UNSET, alias="AvoidTolls")
    """Avoids tolls when calculating routes. Default Value: false Valid Values: false | true"""

    dimensions: Optional[TruckDimensions] = Field(default=UNSET, alias="Dimensions")
    weight: Optional[TruckWeight] = Field(default=UNSET, alias="Weight")


class CalculateRouteTruckModeOptionsDict(TypedDict):
    avoid_ferries: NotRequired[bool]
    avoid_tolls: NotRequired[bool]
    dimensions: NotRequired[TruckDimensionsDict]
    weight: NotRequired[TruckWeightDict]
