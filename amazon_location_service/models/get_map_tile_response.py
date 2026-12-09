from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMapTileResponse(SdkBaseModel):
    blob: Optional[str] = Field(default=UNSET, alias="Blob")
    """Contains Mapbox Vector Tile (MVT) data."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The map tile's content type. For example, application/vnd.mapbox-vector-tile."""

    cache_control: Optional[str] = Field(default=UNSET, alias="CacheControl")
    """The HTTP Cache-Control directive for the value."""


class GetMapTileResponseDict(TypedDict):
    blob: NotRequired[str]
    content_type: NotRequired[str]
    cache_control: NotRequired[str]
