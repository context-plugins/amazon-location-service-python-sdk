from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_key_filter import ApiKeyFilter, ApiKeyFilterDict


class MetadataV0ListKeysRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of resources returned in a single call. Default value: 100"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token specifying which page of results to return in the response. If no token is provided, the
    default page is the first page. Default value: null"""

    filter: Optional[ApiKeyFilter] = Field(default=UNSET, alias="Filter")


class MetadataV0ListKeysRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filter: NotRequired[ApiKeyFilterDict]
