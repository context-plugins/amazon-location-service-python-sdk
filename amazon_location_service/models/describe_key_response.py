from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .api_key_restrictions import ApiKeyRestrictions, ApiKeyRestrictionsDict


class DescribeKeyResponse(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key value/string of an API key."""

    key_arn: str = Field(alias="KeyArn")
    """The Amazon Resource Name (ARN) for the API key resource. Used when you need to specify a resource across all
    Amazon Web Services. Format example: arn:aws:geo:region:account-id:key/ExampleKey"""

    key_name: str = Field(alias="KeyName")
    """The name of the API key resource."""

    restrictions: ApiKeyRestrictions = Field(alias="Restrictions")
    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the API key resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    expire_time: RFC3339DateTime = Field(alias="ExpireTime")
    """The timestamp for when the API key resource will expire in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the API key resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The optional description for the API key resource."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags associated with the API key resource."""


class DescribeKeyResponseDict(TypedDict):
    key: str
    key_arn: str
    key_name: str
    restrictions: ApiKeyRestrictionsDict
    create_time: RFC3339DateTime
    expire_time: RFC3339DateTime
    update_time: RFC3339DateTime
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
