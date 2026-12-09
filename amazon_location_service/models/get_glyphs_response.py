from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetGlyphsResponse(SdkBaseModel):
    blob: Optional[str] = Field(default=UNSET, alias="Blob")
    """The Glyph, as a binary blob."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """Header that represents the format of the response. The response returns the following as the HTTP body."""

    cache_control: Optional[str] = Field(default=UNSET, alias="CacheControl")
    """Header that instructs caching configuration for the client."""

    e_tag: Optional[str] = Field(default=UNSET, alias="ETag")
    """The glyph's Etag."""


class GetGlyphsResponseDict(TypedDict):
    blob: NotRequired[str]
    content_type: NotRequired[str]
    cache_control: NotRequired[str]
    e_tag: NotRequired[str]
