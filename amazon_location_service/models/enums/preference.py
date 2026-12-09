from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Preference(str, Enum):
    """Indicates the preference level of the administrative name. Valid values are Primary and Alternative."""

    ALTERNATIVE = "Alternative"
    PRIMARY = "Primary"

    __str__ = str.__str__


PreferenceOrStr: TypeAlias = Annotated[Preference | str, open_enum_validator(Preference)]
