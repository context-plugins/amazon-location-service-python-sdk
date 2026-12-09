from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetStaticMapResponse(SdkBaseModel):
    blob: Optional[str] = Field(default=UNSET, alias="Blob")
    """The blob represents a map image as a jpeg for the GetStaticMap API."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """Header that represents the format of the response. The response returns the following as the HTTP body."""

    cache_control: Optional[str] = Field(default=UNSET, alias="CacheControl")
    """Header that instructs caching configuration for the client."""

    e_tag: Optional[str] = Field(default=UNSET, alias="ETag")
    """The static map's Etag."""

    pricing_bucket: str = Field(alias="PricingBucket")
    """The pricing bucket for which the request is charged at."""


class GetStaticMapResponseDict(TypedDict):
    blob: NotRequired[str]
    content_type: NotRequired[str]
    cache_control: NotRequired[str]
    e_tag: NotRequired[str]
    pricing_bucket: str
