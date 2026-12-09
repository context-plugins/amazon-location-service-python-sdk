from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateMapResponse(SdkBaseModel):
    map_name: str = Field(alias="MapName")
    """The name of the map resource."""

    map_arn: str = Field(alias="MapArn")
    """The Amazon Resource Name (ARN) for the map resource. Used to specify a resource across all Amazon Web Services.
    Format example: arn:aws:geo:region:account-id:map/ExampleMap"""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the map resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class CreateMapResponseDict(TypedDict):
    map_name: str
    map_arn: str
    create_time: RFC3339DateTime
