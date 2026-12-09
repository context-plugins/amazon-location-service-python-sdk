from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Engine(str, Enum):
    """Vehicle engine type."""

    ELECTRIC = "Electric"
    INTERNAL_COMBUSTION = "InternalCombustion"
    PLUGIN_HYBRID = "PluginHybrid"

    __str__ = str.__str__


EngineOrStr: TypeAlias = Annotated[Engine | str, open_enum_validator(Engine)]
