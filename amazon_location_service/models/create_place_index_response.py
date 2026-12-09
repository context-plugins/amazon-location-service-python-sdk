from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreatePlaceIndexResponse(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name for the place index resource."""

    index_arn: str = Field(alias="IndexArn")
    """The Amazon Resource Name (ARN) for the place index resource. Used to specify a resource across Amazon Web
    Services. Format example: arn:aws:geo:region:account-id:place-index/ExamplePlaceIndex"""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The timestamp for when the place index resource was created in ISO 8601 format: YYYY-MM-DDThh:mm:ss.sssZ."""


class CreatePlaceIndexResponseDict(TypedDict):
    index_name: str
    index_arn: str
    create_time: RFC3339DateTime
