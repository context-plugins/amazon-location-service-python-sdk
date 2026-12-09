from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributionType(str, Enum):
    """The type of the attribution link."""

    DISCLAIMER = "Disclaimer"
    TARIFF = "Tariff"

    __str__ = str.__str__


AttributionTypeOrStr: TypeAlias = Annotated[AttributionType | str, open_enum_validator(AttributionType)]
