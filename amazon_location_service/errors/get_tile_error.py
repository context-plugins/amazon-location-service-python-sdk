from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.geo_maps_validation_exception import GeoMapsValidationException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException

GetTileErrorBody: TypeAlias = (
    GeoMapsValidationException
    | AccessDeniedException
    | ResourceNotFoundException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetTileError:
    def map(self, status_code: int, content: bytes) -> GetTileErrorBody:
        match status_code:
            case 400:
                return decode_json[GeoMapsValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


get_tile_error_mapper: Final[ErrorMapper[GetTileErrorBody]] = _GetTileError()
