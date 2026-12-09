from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobsFilter(SdkBaseModel):
    job_status: Optional[str] = Field(default=UNSET, alias="JobStatus")
    """Filter by job status."""


class JobsFilterDict(TypedDict):
    job_status: NotRequired[str]
