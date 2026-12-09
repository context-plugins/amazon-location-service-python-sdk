from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class StartJobResponse(SdkBaseModel):
    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """Job creation time in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sss."""

    job_arn: str = Field(alias="JobArn")
    """The Amazon Resource Name (ARN) for the job resource. Used when you need to specify a resource across all Amazon
    Web Services. Format example: arn:aws:geo:region:account-id:job/ExampleJob"""

    job_id: str = Field(alias="JobId")
    """Unique job identifier."""

    status: str = Field(alias="Status")
    """Initial job status (always "Pending" for new jobs)."""


class StartJobResponseDict(TypedDict):
    created_at: RFC3339DateTime
    job_arn: str
    job_id: str
    status: str
