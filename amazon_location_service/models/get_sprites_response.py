from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetSpritesResponse(SdkBaseModel):
    blob: Optional[str] = Field(default=UNSET, alias="Blob")
    """The body of the sprite sheet or JSON offset file (image/png or application/json, depending on input)."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """Header that represents the format of the response. The response returns the following as the HTTP body."""

    cache_control: Optional[str] = Field(default=UNSET, alias="CacheControl")
    """Header that instructs caching configuration for the client."""

    e_tag: Optional[str] = Field(default=UNSET, alias="ETag")
    """The sprite's Etag."""


class GetSpritesResponseDict(TypedDict):
    blob: NotRequired[str]
    content_type: NotRequired[str]
    cache_control: NotRequired[str]
    e_tag: NotRequired[str]
