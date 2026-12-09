from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeRouteCalculatorResponse(SdkBaseModel):
    calculator_name: str = Field(alias="CalculatorName")
    """The name of the route calculator resource being described."""

    calculator_arn: str = Field(alias="CalculatorArn")
    """The Amazon Resource Name (ARN) for the Route calculator resource. Use the ARN when you specify a resource across
    Amazon Web Services. Format example: arn:aws:geo:region:account-id:route-calculator/ExampleCalculator"""

    pricing_plan: Optional[str] = Field(default=UNSET, alias="PricingPlan")
    """Always returns RequestBasedUsage."""

    description: str = Field(alias="Description")
    """The optional description of the route calculator resource."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp when the route calculator resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ. For
    example, 2020–07-2T12:15:20.000Z+01:00"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp when the route calculator resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ.
    For example, 2020–07-2T12:15:20.000Z+01:00"""

    data_source: str = Field(alias="DataSource")
    """The data provider of traffic and road network data. Indicates one of the available providers: Esri Grab Here For
    more information about data providers, see Amazon Location Service data providers."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags associated with route calculator resource."""


class DescribeRouteCalculatorResponseDict(TypedDict):
    calculator_name: str
    calculator_arn: str
    pricing_plan: NotRequired[str]
    description: str
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
    data_source: str
    tags: NotRequired[dict[str, str]]
