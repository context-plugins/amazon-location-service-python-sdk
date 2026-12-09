from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .map_configuration_update import MapConfigurationUpdate, MapConfigurationUpdateDict


class MapsV0MapsRequestUpdateMap(SdkBaseModel):
    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Updates the description for the map resource."""

    configuration_update: Optional[MapConfigurationUpdate] = Field(default=UNSET, alias="ConfigurationUpdate")


class MapsV0MapsRequestUpdateMapDict(TypedDict):
    pricing_plan: NotRequired[str]
    description: NotRequired[str]
    configuration_update: NotRequired[MapConfigurationUpdateDict]
