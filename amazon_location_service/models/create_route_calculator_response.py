from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateRouteCalculatorResponse(SdkBaseModel):
    calculator_name: str = Field(alias="CalculatorName")
    """The name of the route calculator resource. For example, ExampleRouteCalculator."""

    calculator_arn: str = Field(alias="CalculatorArn")
    """The Amazon Resource Name (ARN) for the route calculator resource. Use the ARN when you specify a resource across
    all Amazon Web Services. Format example: arn:aws:geo:region:account-id:route-calculator/ExampleCalculator"""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp when the route calculator resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ. For
    example, 2020–07-2T12:15:20.000Z+01:00"""


class CreateRouteCalculatorResponseDict(TypedDict):
    calculator_name: str
    calculator_arn: str
    create_time: RFC3339DateTime
