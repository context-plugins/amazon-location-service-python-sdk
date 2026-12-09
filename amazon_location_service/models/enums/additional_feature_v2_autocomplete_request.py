from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalFeatureV2AutocompleteRequest(str, Enum):
    CORE = "Core"

    __str__ = str.__str__


AdditionalFeatureV2AutocompleteRequestOrStr: TypeAlias = Annotated[
    AdditionalFeatureV2AutocompleteRequest | str, open_enum_validator(AdditionalFeatureV2AutocompleteRequest)
]
