from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GeofencingV0CollectionsListGeofencesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token specifying which page of results to return in the response. If no token is provided, the
    default page is the first page. Default value: null"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of geofences returned in a single call. Default value: 100"""


class GeofencingV0CollectionsListGeofencesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
