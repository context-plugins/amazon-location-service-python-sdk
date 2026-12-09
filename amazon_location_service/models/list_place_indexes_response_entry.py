from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListPlaceIndexesResponseEntry(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the place index resource."""

    description: str = Field(alias="Description")
    """The optional description for the place index resource."""

    data_source: str = Field(alias="DataSource")
    """The data provider of geospatial data. Values can be one of the following: Esri Grab Here For more information
    about data providers, see Amazon Location Service data providers."""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. Always returns RequestBasedUsage."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the place index resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the place index resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class ListPlaceIndexesResponseEntryDict(TypedDict):
    index_name: str
    description: str
    data_source: str
    pricing_plan: NotRequired[str]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
