from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateTrackerResponse(SdkBaseModel):
    tracker_name: str = Field(alias="TrackerName")
    """The name of the updated tracker resource."""

    tracker_arn: str = Field(alias="TrackerArn")
    """The Amazon Resource Name (ARN) of the updated tracker resource. Used to specify a resource across AWS. Format
    example: arn:aws:geo:region:account-id:tracker/ExampleTracker"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the tracker resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class UpdateTrackerResponseDict(TypedDict):
    tracker_name: str
    tracker_arn: str
    update_time: RFC3339DateTime
