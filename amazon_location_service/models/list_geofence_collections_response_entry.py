from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListGeofenceCollectionsResponseEntry(SdkBaseModel):
    collection_name: str = Field(alias="CollectionName")
    """The name of the geofence collection."""

    description: str = Field(alias="Description")
    """The description for the geofence collection"""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. Always returns RequestBasedUsage."""

    pricing_plan_data_source: Optional[str] = Field(default=UNSET, alias="PricingPlanDataSource")
    """No longer used. Always returns an empty string."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the geofence collection was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """Specifies a timestamp for when the resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ"""


class ListGeofenceCollectionsResponseEntryDict(TypedDict):
    collection_name: str
    description: str
    pricing_plan: NotRequired[str]
    pricing_plan_data_source: NotRequired[str]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
