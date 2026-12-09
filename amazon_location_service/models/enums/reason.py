from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """The field where the invalid entry was detected."""

    UNKNOWN_OPERATION = "UnknownOperation"
    MISSING = "Missing"
    CANNOT_PARSE = "CannotParse"
    FIELD_VALIDATION_FAILED = "FieldValidationFailed"
    OTHER = "Other"
    UNKNOWN_FIELD = "UnknownField"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
