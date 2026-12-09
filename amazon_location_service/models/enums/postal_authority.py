from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PostalAuthority(str, Enum):
    """The postal authority or entity. This could be a governmental authority, a regulatory authority, or a designated
    postal operator."""

    USPS = "Usps"

    __str__ = str.__str__


PostalAuthorityOrStr: TypeAlias = Annotated[PostalAuthority | str, open_enum_validator(PostalAuthority)]
