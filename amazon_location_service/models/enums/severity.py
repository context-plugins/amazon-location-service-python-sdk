from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Severity(str, Enum):
    """Severity of the incident Critical - The part of the route the incident affects is unusable. Major- Major impact
    on the leg duration, for example stop and go Minor- Minor impact on the leg duration, for example traffic jam Low -
    Low on duration, for example slightly increased traffic"""

    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

    __str__ = str.__str__


SeverityOrStr: TypeAlias = Annotated[Severity | str, open_enum_validator(Severity)]
