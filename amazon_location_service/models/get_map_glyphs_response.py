from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMapGlyphsResponse(SdkBaseModel):
    blob: Optional[str] = Field(default=UNSET, alias="Blob")
    """The glyph, as binary blob."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The map glyph content type. For example, application/octet-stream."""

    cache_control: Optional[str] = Field(default=UNSET, alias="CacheControl")
    """The HTTP Cache-Control directive for the value."""


class GetMapGlyphsResponseDict(TypedDict):
    blob: NotRequired[str]
    content_type: NotRequired[str]
    cache_control: NotRequired[str]
