from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelJobResponse(SdkBaseModel):
    job_arn: str = Field(alias="JobArn")
    """Amazon Resource Name (ARN) of the cancelled job."""

    job_id: str = Field(alias="JobId")
    """Unique job identifier."""

    status: str = Field(alias="Status")
    """Job status after cancellation request."""


class CancelJobResponseDict(TypedDict):
    job_arn: str
    job_id: str
    status: str
