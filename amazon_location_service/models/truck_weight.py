from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TruckWeight(SdkBaseModel):
    total: Optional[float] = Field(default=UNSET, alias="Total")
    """The total weight of the truck. For example, 3500."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The unit of measurement to use for the truck weight. Default Value: Kilograms"""


class TruckWeightDict(TypedDict):
    total: NotRequired[float]
    unit: NotRequired[str]
