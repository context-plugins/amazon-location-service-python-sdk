from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateKeyResponse(SdkBaseModel):
    key_arn: str = Field(alias="KeyArn")
    """The Amazon Resource Name (ARN) for the API key resource. Used when you need to specify a resource across all
    Amazon Web Services. Format example: arn:aws:geo:region:account-id:key/ExampleKey"""

    key_name: str = Field(alias="KeyName")
    """The name of the API key resource."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the API key resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class UpdateKeyResponseDict(TypedDict):
    key_arn: str
    key_name: str
    update_time: RFC3339DateTime
