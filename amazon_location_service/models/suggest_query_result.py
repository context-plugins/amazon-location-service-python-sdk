from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_type import QueryTypeOrStr


class SuggestQueryResult(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """QueryId can be used to complete a follow up query through the SearchText API. The QueryId retains context from
    the original Suggest request such as filters, political view and language. See the SearchText API documentation for
    more details SearchText API docs. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
    The fields QueryText, and QueryID are mutually exclusive."""

    query_type: Optional[QueryTypeOrStr] = Field(default=UNSET, alias="QueryType")
    """The query type. Category queries will search for places which have an entry matching the given category, for
    example "doctor office". BusinessChain queries will search for instances of a given business. Not supported in
    ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""


class SuggestQueryResultDict(TypedDict):
    query_id: NotRequired[str]
    query_type: NotRequired[QueryTypeOrStr]
