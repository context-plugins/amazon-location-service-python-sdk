from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GeofencingV0CollectionsRequestUpdateGeofenceCollection(SdkBaseModel):
    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. If included, the only allowed value is RequestBasedUsage."""

    pricing_plan_data_source: Optional[str] = Field(default=UNSET, alias="PricingPlanDataSource")
    """This parameter is no longer used."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Updates the description for the geofence collection."""


class GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict(TypedDict):
    pricing_plan: NotRequired[str]
    pricing_plan_data_source: NotRequired[str]
    description: NotRequired[str]
