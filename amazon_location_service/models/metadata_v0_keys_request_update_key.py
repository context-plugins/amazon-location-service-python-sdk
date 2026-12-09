from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .api_key_restrictions import ApiKeyRestrictions, ApiKeyRestrictionsDict


class MetadataV0KeysRequestUpdateKey(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Updates the description for the API key resource."""

    expire_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpireTime")
    """Updates the timestamp for when the API key resource will expire in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""

    no_expiry: Optional[bool] = Field(default=UNSET, alias="NoExpiry")
    """Whether the API key should expire. Set to true to set the API key to have no expiration time."""

    force_update: Optional[bool] = Field(default=UNSET, alias="ForceUpdate")
    """The boolean flag to be included for updating ExpireTime or Restrictions details. Must be set to true to update an
    API key resource that has been used in the past 7 days. False if force update is not preferred Default value:
    False"""

    restrictions: Optional[ApiKeyRestrictions] = Field(default=UNSET, alias="Restrictions")


class MetadataV0KeysRequestUpdateKeyDict(TypedDict):
    description: NotRequired[str]
    expire_time: NotRequired[RFC3339DateTime]
    no_expiry: NotRequired[bool]
    force_update: NotRequired[bool]
    restrictions: NotRequired[ApiKeyRestrictionsDict]
