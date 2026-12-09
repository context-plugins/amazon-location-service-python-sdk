from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict


class DescribePlaceIndexResponse(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the place index resource being described."""

    index_arn: str = Field(alias="IndexArn")
    """The Amazon Resource Name (ARN) for the place index resource. Used to specify a resource across Amazon Web
    Services. Format example: arn:aws:geo:region:account-id:place-index/ExamplePlaceIndex"""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """No longer used. Always returns RequestBasedUsage."""

    description: str = Field(alias="Description")
    """The optional description for the place index resource."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the place index resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the place index resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    data_source: str = Field(alias="DataSource")
    """The data provider of geospatial data. Values can be one of the following: Esri Grab Here For more information
    about data providers, see Amazon Location Service data providers."""

    data_source_configuration: DataSourceConfiguration = Field(alias="DataSourceConfiguration")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags associated with place index resource."""


class DescribePlaceIndexResponseDict(TypedDict):
    index_name: str
    index_arn: str
    pricing_plan: NotRequired[str]
    description: str
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
    data_source: str
    data_source_configuration: DataSourceConfigurationDict
    tags: NotRequired[dict[str, str]]
