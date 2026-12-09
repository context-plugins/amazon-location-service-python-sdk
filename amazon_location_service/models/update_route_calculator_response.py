from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateRouteCalculatorResponse(SdkBaseModel):
    calculator_name: str = Field(alias="CalculatorName")
    """The name of the updated route calculator resource."""

    calculator_arn: str = Field(alias="CalculatorArn")
    """The Amazon Resource Name (ARN) of the updated route calculator resource. Used to specify a resource across AWS.
    Format example: arn:aws:geo:region:account-id:route- calculator/ExampleCalculator"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the route calculator was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class UpdateRouteCalculatorResponseDict(TypedDict):
    calculator_name: str
    calculator_arn: str
    update_time: RFC3339DateTime
