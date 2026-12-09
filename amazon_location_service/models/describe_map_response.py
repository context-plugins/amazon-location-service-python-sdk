from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .map_configuration import MapConfiguration, MapConfigurationDict


class DescribeMapResponse(SdkBaseModel):
    map_name: str = Field(alias="MapName")
    """The map style selected from an available provider."""

    map_arn: str = Field(alias="MapArn")
    """The Amazon Resource Name (ARN) for the map resource. Used to specify a resource across all Amazon Web Services.
    Format example: arn:aws:geo:region:account-id:map/ExampleMap"""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. Always returns RequestBasedUsage."""

    data_source: str = Field(alias="DataSource")
    """Specifies the data provider for the associated map tiles."""

    configuration: MapConfiguration = Field(alias="Configuration")
    description: str = Field(alias="Description")
    """The optional description for the map resource."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags associated with the map resource."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the map resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the map resource was last update in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class DescribeMapResponseDict(TypedDict):
    map_name: str
    map_arn: str
    pricing_plan: NotRequired[str]
    data_source: str
    configuration: MapConfigurationDict
    description: str
    tags: NotRequired[dict[str, str]]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
