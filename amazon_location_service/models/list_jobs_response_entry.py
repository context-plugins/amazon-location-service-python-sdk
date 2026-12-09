from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .job_action_options import JobActionOptions, JobActionOptionsDict
from .job_error import JobError, JobErrorDict
from .job_input_options import JobInputOptions, JobInputOptionsDict
from .job_output_options import JobOutputOptions, JobOutputOptionsDict


class ListJobsResponseEntry(SdkBaseModel):
    action: str = Field(alias="Action")
    """Action performed by the job."""

    action_options: Optional[JobActionOptions] = Field(default=UNSET, alias="ActionOptions")
    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """Job creation time in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sss."""

    execution_role_arn: str = Field(alias="ExecutionRoleArn")
    """IAM role used for job execution."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndedAt")
    """Job completion time in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sss. Only returned for jobs in a terminal status:
    Completed | Failed | Cancelled."""

    error: Optional[JobError] = Field(default=UNSET, alias="Error")
    input_options: JobInputOptions = Field(alias="InputOptions")
    job_id: str = Field(alias="JobId")
    """Unique job identifier."""

    job_arn: str = Field(alias="JobArn")
    """Amazon Resource Name (ARN) of the job."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Job name (if provided during creation)."""

    output_options: JobOutputOptions = Field(alias="OutputOptions")
    status: str = Field(alias="Status")
    """Current job status."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """Last update time in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sss."""


class ListJobsResponseEntryDict(TypedDict):
    action: str
    action_options: NotRequired[JobActionOptionsDict]
    created_at: RFC3339DateTime
    execution_role_arn: str
    ended_at: NotRequired[RFC3339DateTime]
    error: NotRequired[JobErrorDict]
    input_options: JobInputOptionsDict
    job_id: str
    job_arn: str
    name: NotRequired[str]
    output_options: JobOutputOptionsDict
    status: str
    updated_at: RFC3339DateTime
