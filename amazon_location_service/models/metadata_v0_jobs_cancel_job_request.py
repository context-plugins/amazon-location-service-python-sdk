from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MetadataV0JobsCancelJobRequest(SdkBaseModel):
    job_id: str = Field(alias="JobId")
    """The unique identifier of the job to cancel."""


class MetadataV0JobsCancelJobRequestDict(TypedDict):
    job_id: str
