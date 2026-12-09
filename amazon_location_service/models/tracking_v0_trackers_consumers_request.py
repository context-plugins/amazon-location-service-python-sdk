from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TrackingV0TrackersConsumersRequest(SdkBaseModel):
    consumer_arn: str = Field(alias="ConsumerArn")
    """The Amazon Resource Name (ARN) for the geofence collection to be associated to tracker resource. Used when you
    need to specify a resource across all Amazon Web Services. Format example:
    arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollectionConsumer"""


class TrackingV0TrackersConsumersRequestDict(TypedDict):
    consumer_arn: str
