from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .api_key_restrictions import ApiKeyRestrictions, ApiKeyRestrictionsDict


class MetadataV0KeysRequest(SdkBaseModel):
    key_name: str = Field(alias="KeyName")
    """A custom name for the API key resource. Requirements: Contain only alphanumeric characters (A–Z, a–z, 0–9),
    hyphens (-), periods (.), and underscores (_). Must be a unique API key name. No spaces allowed. For example,
    ExampleAPIKey."""

    restrictions: ApiKeyRestrictions = Field(alias="Restrictions")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description for the API key resource."""

    expire_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpireTime")
    """The optional timestamp for when the API key resource will expire in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ.
    One of NoExpiry or ExpireTime must be set."""

    no_expiry: Optional[bool] = Field(default=UNSET, alias="NoExpiry")
    """Optionally set to true to set no expiration time for the API key. One of NoExpiry or ExpireTime must be set."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Applies one or more tags to the map resource. A tag is a key-value pair that helps manage, identify, search, and
    filter your resources by labelling them. Format: "key" : "value" Restrictions: Maximum 50 tags per resource Each
    resource tag must be unique with a maximum of one value. Maximum key length: 128 Unicode characters in UTF-8 Maximum
    value length: 256 Unicode characters in UTF-8 Can use alphanumeric characters (A–Z, a–z, 0–9), and the following
    characters: + - = . _ : / @. Cannot use "aws:" as a prefix for a key."""


class MetadataV0KeysRequestDict(TypedDict):
    key_name: str
    restrictions: ApiKeyRestrictionsDict
    description: NotRequired[str]
    expire_time: NotRequired[RFC3339DateTime]
    no_expiry: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
