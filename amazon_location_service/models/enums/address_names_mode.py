from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressNamesMode(str, Enum):
    """Specifies how address names are returned. If not set, the service returns normalized (official) names by default.
    When set to Matched, address names in the response are based on the input query rather than official names. When set
    to Administrative, the service returns the official administrative names for address components. Administrative
    currently applies only to addresses in the United States."""

    MATCHED = "Matched"
    ADMINISTRATIVE = "Administrative"

    __str__ = str.__str__


AddressNamesModeOrStr: TypeAlias = Annotated[AddressNamesMode | str, open_enum_validator(AddressNamesMode)]
