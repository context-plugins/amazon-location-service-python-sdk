from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.record_type_code import RecordTypeCodeOrStr


class UspsZipPlus4(SdkBaseModel):
    record_type_code: Optional[RecordTypeCodeOrStr] = Field(default=UNSET, alias="RecordTypeCode")
    """The USPS ZIP+4 Record Type Code."""


class UspsZipPlus4Dict(TypedDict):
    record_type_code: NotRequired[RecordTypeCodeOrStr]
