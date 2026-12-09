from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMapSpritesResponse(SdkBaseModel):
    blob: Optional[str] = Field(default=UNSET, alias="Blob")
    """Contains the body of the sprite sheet or JSON offset ﬁle."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The content type of the sprite sheet and offsets. For example, the sprite sheet content type is image/png, and
    the sprite offset JSON document is application/json."""

    cache_control: Optional[str] = Field(default=UNSET, alias="CacheControl")
    """The HTTP Cache-Control directive for the value."""


class GetMapSpritesResponseDict(TypedDict):
    blob: NotRequired[str]
    content_type: NotRequired[str]
    cache_control: NotRequired[str]
