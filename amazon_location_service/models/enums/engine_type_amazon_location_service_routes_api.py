from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineTypeAmazonLocationServiceRoutesApi(str, Enum):
    """Engine type of the vehicle. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers."""

    ELECTRIC = "Electric"
    INTERNAL_COMBUSTION = "InternalCombustion"
    PLUGIN_HYBRID = "PluginHybrid"

    __str__ = str.__str__


EngineTypeAmazonLocationServiceRoutesApiOrStr: TypeAlias = Annotated[
    EngineTypeAmazonLocationServiceRoutesApi | str, open_enum_validator(EngineTypeAmazonLocationServiceRoutesApi)
]
