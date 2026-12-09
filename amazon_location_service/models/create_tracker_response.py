from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateTrackerResponse(SdkBaseModel):
    tracker_name: str = Field(alias="TrackerName")
    """The name of the tracker resource."""

    tracker_arn: str = Field(alias="TrackerArn")
    """The Amazon Resource Name (ARN) for the tracker resource. Used when you need to specify a resource across all
    Amazon Web Services. Format example: arn:aws:geo:region:account-id:tracker/ExampleTracker"""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the tracker resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class CreateTrackerResponseDict(TypedDict):
    tracker_name: str
    tracker_arn: str
    create_time: RFC3339DateTime
