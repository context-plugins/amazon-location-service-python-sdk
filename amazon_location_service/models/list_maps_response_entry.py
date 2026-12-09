from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListMapsResponseEntry(SdkBaseModel):
    map_name: str = Field(alias="MapName")
    """The name of the associated map resource."""

    description: str = Field(alias="Description")
    """The description for the map resource."""

    data_source: str = Field(alias="DataSource")
    """Specifies the data provider for the associated map tiles."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. Always returns RequestBasedUsage."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the map resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the map resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class ListMapsResponseEntryDict(TypedDict):
    map_name: str
    description: str
    data_source: str
    pricing_plan: NotRequired[str]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
