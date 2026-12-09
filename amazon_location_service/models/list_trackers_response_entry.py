from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListTrackersResponseEntry(SdkBaseModel):
    tracker_name: str = Field(alias="TrackerName")
    """The name of the tracker resource."""

    description: str = Field(alias="Description")
    """The description for the tracker resource."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """Always returns RequestBasedUsage."""

    pricing_plan_data_source: Optional[str] = Field(default=UNSET, alias="PricingPlanDataSource")
    """No longer used. Always returns an empty string."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the tracker resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp at which the device's position was determined. Uses ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class ListTrackersResponseEntryDict(TypedDict):
    tracker_name: str
    description: str
    pricing_plan: NotRequired[str]
    pricing_plan_data_source: NotRequired[str]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
