from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Gate(str, Enum):
    """Attributes corresponding to a gate. The gate is present at the end of the returned span."""

    EMERGENCY = "Emergency"
    KEY_ACCESS = "KeyAccess"
    PERMISSION_REQUIRED = "PermissionRequired"

    __str__ = str.__str__


GateOrStr: TypeAlias = Annotated[Gate | str, open_enum_validator(Gate)]
