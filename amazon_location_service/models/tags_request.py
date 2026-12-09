from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str] = Field(alias="Tags")
    """Applies one or more tags to specific resource. A tag is a key-value pair that helps you manage, identify, search,
    and filter your resources. Format: "key" : "value" Restrictions: Maximum 50 tags per resource. Each tag key must be
    unique and must have exactly one associated value. Maximum key length: 128 Unicode characters in UTF-8. Maximum
    value length: 256 Unicode characters in UTF-8. Can use alphanumeric characters (A–Z, a–z, 0–9), and the following
    characters: + - = . _ : / @ Cannot use "aws:" as a prefix for a key."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
