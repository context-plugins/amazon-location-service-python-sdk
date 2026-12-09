from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordTypeCode(str, Enum):
    """The USPS ZIP+4 Record Type Code."""

    FIRM = "Firm"
    GENERAL = "General"
    HIGH_RISE = "HighRise"
    POST_OFFICE_BOX = "PostOfficeBox"
    RURAL = "Rural"
    STREET = "Street"

    __str__ = str.__str__


RecordTypeCodeOrStr: TypeAlias = Annotated[RecordTypeCode | str, open_enum_validator(RecordTypeCode)]
