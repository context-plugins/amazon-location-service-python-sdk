from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WeightPerAxleGroup(SdkBaseModel):
    single: Optional[int] = Field(default=UNSET, alias="Single")
    """Total weight in kilograms for single axle configurations. Unit: kilograms"""

    tandem: Optional[int] = Field(default=UNSET, alias="Tandem")
    """Total weight in kilograms for tandem (two adjacent) axle configurations. Unit: kilograms"""

    triple: Optional[int] = Field(default=UNSET, alias="Triple")
    """Total weight in kilograms for triple (three adjacent) axle configurations. Unit: kilograms"""

    quad: Optional[int] = Field(default=UNSET, alias="Quad")
    """Total weight in kilograms for quad (four adjacent) axle configurations. Unit: kilograms"""

    quint: Optional[int] = Field(default=UNSET, alias="Quint")
    """Total weight in kilograms for quint (five adjacent) axle configurations. Unit: kilograms"""


class WeightPerAxleGroupDict(TypedDict):
    single: NotRequired[int]
    tandem: NotRequired[int]
    triple: NotRequired[int]
    quad: NotRequired[int]
    quint: NotRequired[int]
