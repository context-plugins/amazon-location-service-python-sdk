from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonVariantHwloux(str, Enum):
    """Test stub for reason"""

    UNKNOWN_OPERATION = "UnknownOperation"
    MISSING = "Missing"
    CANNOT_PARSE = "CannotParse"
    FIELD_VALIDATION_FAILED = "FieldValidationFailed"
    OTHER = "Other"
    UNKNOWN_FIELD = "UnknownField"

    __str__ = str.__str__


ReasonVariantHwlouxOrStr: TypeAlias = Annotated[ReasonVariantHwloux | str, open_enum_validator(ReasonVariantHwloux)]
