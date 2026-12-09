from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateKeyResponse(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key value/string of an API key. This value is used when making API calls to authorize the call. For example,
    see GetMapGlyphs."""

    key_arn: str = Field(alias="KeyArn")
    """The Amazon Resource Name (ARN) for the API key resource. Used when you need to specify a resource across all
    Amazon Web Services. Format example: arn:aws:geo:region:account-id:key/ExampleKey"""

    key_name: str = Field(alias="KeyName")
    """The name of the API key resource."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the API key resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class CreateKeyResponseDict(TypedDict):
    key: str
    key_arn: str
    key_name: str
    create_time: RFC3339DateTime
