from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_action_options import JobActionOptions, JobActionOptionsDict
from .job_input_options import JobInputOptions, JobInputOptionsDict
from .job_output_options import JobOutputOptions, JobOutputOptionsDict


class MetadataV0JobsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique identifier for this request to ensure idempotency."""

    action: str = Field(alias="Action")
    """The action to perform on the input data."""

    action_options: Optional[JobActionOptions] = Field(default=UNSET, alias="ActionOptions")
    execution_role_arn: str = Field(alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that Amazon Location Service assumes during job processing. Amazon
    Location Service uses this role to access the input and output locations specified for the job. The IAM role must be
    created in the same Amazon Web Services account where you plan to run your job. For more information about
    configuring IAM roles for Amazon Location jobs, see Configure IAM permissions in the Amazon Location Service
    Developer Guide."""

    input_options: JobInputOptions = Field(alias="InputOptions")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """An optional name for the job resource."""

    output_options: JobOutputOptions = Field(alias="OutputOptions")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags and corresponding values to be associated with the job."""


class MetadataV0JobsRequestDict(TypedDict):
    client_token: NotRequired[str]
    action: str
    action_options: NotRequired[JobActionOptionsDict]
    execution_role_arn: str
    input_options: JobInputOptionsDict
    name: NotRequired[str]
    output_options: JobOutputOptionsDict
    tags: NotRequired[dict[str, str]]
