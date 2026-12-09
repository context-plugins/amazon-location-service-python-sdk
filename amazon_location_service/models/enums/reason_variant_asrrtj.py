from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonVariantAsrrtj(str, Enum):
    """A message with the reason for the validation exception error."""

    UNKNOWN_OPERATION = "UnknownOperation"
    MISSING = "Missing"
    CANNOT_PARSE = "CannotParse"
    FIELD_VALIDATION_FAILED = "FieldValidationFailed"
    OTHER = "Other"
    UNKNOWN_FIELD = "UnknownField"

    __str__ = str.__str__


ReasonVariantAsrrtjOrStr: TypeAlias = Annotated[ReasonVariantAsrrtj | str, open_enum_validator(ReasonVariantAsrrtj)]
