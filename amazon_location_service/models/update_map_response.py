from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateMapResponse(SdkBaseModel):
    map_name: str = Field(alias="MapName")
    """The name of the updated map resource."""

    map_arn: str = Field(alias="MapArn")
    """The Amazon Resource Name (ARN) of the updated map resource. Used to specify a resource across AWS. Format
    example: arn:aws:geo:region:account-id:map/ExampleMap"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the map resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class UpdateMapResponseDict(TypedDict):
    map_name: str
    map_arn: str
    update_time: RFC3339DateTime
