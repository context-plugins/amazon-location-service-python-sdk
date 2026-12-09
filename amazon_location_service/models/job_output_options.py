from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JobOutputOptions(SdkBaseModel):
    format: str = Field(alias="Format")
    """Output data format. Currently only "Parquet" is supported."""

    location: str = Field(alias="Location")
    """S3 ARN or URI where output files will be written. The Amazon S3 bucket must exist in the same Amazon Web Services
    region where you plan to run your job."""


class JobOutputOptionsDict(TypedDict):
    format: str
    location: str
