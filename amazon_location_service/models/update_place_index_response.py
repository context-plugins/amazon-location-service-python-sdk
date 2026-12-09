from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdatePlaceIndexResponse(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the updated place index resource."""

    index_arn: str = Field(alias="IndexArn")
    """The Amazon Resource Name (ARN) of the upated place index resource. Used to specify a resource across Amazon Web
    Services. Format example: arn:aws:geo:region:account-id:place- index/ExamplePlaceIndex"""

    update_time: RFC3339DateTime = Field(alias="UpdateTime")
    """The timestamp for when the place index resource was last updated in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class UpdatePlaceIndexResponseDict(TypedDict):
    index_name: str
    index_arn: str
    update_time: RFC3339DateTime
