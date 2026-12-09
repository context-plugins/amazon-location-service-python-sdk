from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags that have been applied to the specified resource. Tags are mapped from the tag key to the tag value:
    "TagKey" : "TagValue". Format example: {"tag1" : "value1", "tag2" : "value2"}"""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
