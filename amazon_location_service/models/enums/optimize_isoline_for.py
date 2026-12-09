from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptimizeIsolineFor(str, Enum):
    """Controls the trade-off between calculation speed and isoline precision. Choose FastCalculation for quicker
    results with less detail, AccurateCalculation for more precise results, or BalancedCalculation for a middle ground.
    Default value: BalancedCalculation"""

    ACCURATE_CALCULATION = "AccurateCalculation"
    BALANCED_CALCULATION = "BalancedCalculation"
    FAST_CALCULATION = "FastCalculation"

    __str__ = str.__str__


OptimizeIsolineForOrStr: TypeAlias = Annotated[OptimizeIsolineFor | str, open_enum_validator(OptimizeIsolineFor)]
