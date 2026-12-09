from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .job_action_options import JobActionOptions, JobActionOptionsDict
from .job_error import JobError, JobErrorDict
from .job_input_options import JobInputOptions, JobInputOptionsDict
from .job_output_options import JobOutputOptions, JobOutputOptionsDict


class GetJobResponse(SdkBaseModel):
    action: str = Field(alias="Action")
    """Action performed by the job."""

    action_options: Optional[JobActionOptions] = Field(default=UNSET, alias="ActionOptions")
    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """Job creation time in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sss."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndedAt")
    """Job completion time in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sss. Only returned for jobs in a terminal status:
    Completed | Failed | Cancelled."""

    error: Optional[JobError] = Field(default=UNSET, alias="Error")
    execution_role_arn: str = Field(alias="ExecutionRoleArn")
    """IAM role used for permissions when running the job."""

    input_options: JobInputOptions = Field(alias="InputOptions")
    job_arn: str = Field(alias="JobArn")
    """Amazon Resource Name (ARN) of the specified job."""

    job_id: str = Field(alias="JobId")
    """Unique job identifier."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Job name (if provided during creation)."""

    output_options: JobOutputOptions = Field(alias="OutputOptions")
    status: str = Field(alias="Status")
    """Current job status."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """Last update time in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sss."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags and corresponding values associated with the specified job."""


class GetJobResponseDict(TypedDict):
    action: str
    action_options: NotRequired[JobActionOptionsDict]
    created_at: RFC3339DateTime
    ended_at: NotRequired[RFC3339DateTime]
    error: NotRequired[JobErrorDict]
    execution_role_arn: str
    input_options: JobInputOptionsDict
    job_arn: str
    job_id: str
    name: NotRequired[str]
    output_options: JobOutputOptionsDict
    status: str
    updated_at: RFC3339DateTime
    tags: NotRequired[dict[str, str]]
