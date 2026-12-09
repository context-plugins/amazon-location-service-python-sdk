from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JobInputOptions(SdkBaseModel):
    location: str = Field(alias="Location")
    """S3 ARN or URI where input files are stored. The Amazon S3 bucket must be created in the same Amazon Web Services
    region where you plan to run your job."""

    format: str = Field(alias="Format")
    """Input data format. Currently only Parquet is supported. Input files have a limitation of 10gb per file, and 1gb
    per Parquet row-group within the file."""


class JobInputOptionsDict(TypedDict):
    location: str
    format: str
