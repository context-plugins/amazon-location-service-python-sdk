from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutesV0ListCalculatorsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional maximum number of results returned in a single call. Default Value: 100"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token specifying which page of results to return in the response. If no token is provided, the
    default page is the first page. Default Value: null"""


class RoutesV0ListCalculatorsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
