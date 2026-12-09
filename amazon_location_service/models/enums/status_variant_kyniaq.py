from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantKyniaq(str, Enum):
    """The status of the departure."""

    ADDED = "Added"
    CANCELLED = "Cancelled"
    REPLACED = "Replaced"
    SCHEDULED = "Scheduled"

    __str__ = str.__str__


StatusVariantKyniaqOrStr: TypeAlias = Annotated[StatusVariantKyniaq | str, open_enum_validator(StatusVariantKyniaq)]
