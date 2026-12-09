from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_jobs_response_entry import ListJobsResponseEntry, ListJobsResponseEntryDict


class ListJobsResponse(SdkBaseModel):
    entries: list[ListJobsResponseEntry] = Field(alias="Entries")
    """List of jobs in your Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for retrieving the next page (present if more results available)."""


class ListJobsResponseDict(TypedDict):
    entries: list[ListJobsResponseEntryDict]
    next_token: NotRequired[str]
