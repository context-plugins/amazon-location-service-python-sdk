from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .jobs_filter import JobsFilter, JobsFilterDict


class MetadataV0JobsListJobsRequest(SdkBaseModel):
    filter: Optional[JobsFilter] = Field(default=UNSET, alias="Filter")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of jobs to return."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token specifying which page of results to return in the response. If no token is provided, the
    default page is the first page."""


class MetadataV0JobsListJobsRequestDict(TypedDict):
    filter: NotRequired[JobsFilterDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
