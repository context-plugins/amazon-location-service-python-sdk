from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TrackingV0TrackersDevicesListPositionsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token specifying which page of results to return in the response. If no token is provided, the
    default page is the first page. Default value: null"""

    start_time_inclusive: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimeInclusive")
    """Specify the start time for the position history in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ. By default, the
    value will be 24 hours prior to the time that the request is made. Requirement: The time specified for
    StartTimeInclusive must be before EndTimeExclusive."""

    end_time_exclusive: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTimeExclusive")
    """Specify the end time for the position history in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ. By default, the value
    will be the time that the request is made. Requirement: The time specified for EndTimeExclusive must be after the
    time for StartTimeInclusive."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An optional limit for the number of device positions returned in a single call. Default value: 100"""


class TrackingV0TrackersDevicesListPositionsRequestDict(TypedDict):
    next_token: NotRequired[str]
    start_time_inclusive: NotRequired[RFC3339DateTime]
    end_time_exclusive: NotRequired[RFC3339DateTime]
    max_results: NotRequired[int]
