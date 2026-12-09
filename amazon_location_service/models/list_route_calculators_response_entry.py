from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListRouteCalculatorsResponseEntry(SdkBaseModel):
    calculator_name: str = Field(alias="CalculatorName")
    """The name of the route calculator resource."""

    description: str = Field(alias="Description")
    """The optional description of the route calculator resource."""

    data_source: str = Field(alias="DataSource")
    """The data provider of traffic and road network data. Indicates one of the available providers: Esri Grab Here For
    more information about data providers, see Amazon Location Service data providers."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """Always returns RequestBasedUsage."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp when the route calculator resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ. For
    example, 2020–07-2T12:15:20.000Z+01:00"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp when the route calculator resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ.
    For example, 2020–07-2T12:15:20.000Z+01:00"""


class ListRouteCalculatorsResponseEntryDict(TypedDict):
    calculator_name: str
    description: str
    data_source: str
    pricing_plan: NotRequired[str]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
