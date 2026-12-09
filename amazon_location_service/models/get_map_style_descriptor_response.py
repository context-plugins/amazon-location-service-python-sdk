from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMapStyleDescriptorResponse(SdkBaseModel):
    blob: Optional[str] = Field(default=UNSET, alias="Blob")
    """Contains the body of the style descriptor."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The style descriptor's content type. For example, application/json."""

    cache_control: Optional[str] = Field(default=UNSET, alias="CacheControl")
    """The HTTP Cache-Control directive for the value."""


class GetMapStyleDescriptorResponseDict(TypedDict):
    blob: NotRequired[str]
    content_type: NotRequired[str]
    cache_control: NotRequired[str]
