from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .api_key_restrictions import ApiKeyRestrictions, ApiKeyRestrictionsDict


class ListKeysResponseEntry(SdkBaseModel):
    key_name: str = Field(alias="KeyName")
    """The name of the API key resource."""

    expire_time: RFC3339DateTime = Field(alias="ExpireTime")
    """The timestamp for when the API key resource will expire, in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The optional description for the API key resource."""

    restrictions: ApiKeyRestrictions = Field(alias="Restrictions")
    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp of when the API key was created, in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp of when the API key was last updated, in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class ListKeysResponseEntryDict(TypedDict):
    key_name: str
    expire_time: RFC3339DateTime
    description: NotRequired[str]
    restrictions: ApiKeyRestrictionsDict
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
