from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RouteEmissionType(SdkBaseModel):
    co2_emission_class: Optional[str] = Field(default=UNSET, alias="Co2EmissionClass")
    """The CO 2 emission classes."""

    type_: str = Field(alias="Type")
    """Type of the emission. Valid values: Euro1, Euro2, Euro3, Euro4, Euro5, Euro6, EuroEev"""


class RouteEmissionTypeDict(TypedDict):
    co2_emission_class: NotRequired[str]
    type_: str
