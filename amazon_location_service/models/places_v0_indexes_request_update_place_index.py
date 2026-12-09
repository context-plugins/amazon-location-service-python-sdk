from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict


class PlacesV0IndexesRequestUpdatePlaceIndex(SdkBaseModel):
    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Updates the description for the place index resource."""

    data_source_configuration: Optional[DataSourceConfiguration] = Field(default=UNSET, alias="DataSourceConfiguration")


class PlacesV0IndexesRequestUpdatePlaceIndexDict(TypedDict):
    pricing_plan: NotRequired[str]
    description: NotRequired[str]
    data_source_configuration: NotRequired[DataSourceConfigurationDict]
