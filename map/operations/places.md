<!-- Generated file — do not edit; regenerated with the SDK. -->

# Places — operations

Accessor: `client.places` · Source: `amazon_location_service/apis/places.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.places.create_place_index

- **Route**: `POST /places/v0/indexes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_place_index(*, body: PlacesV0IndexesRequest | PlacesV0IndexesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePlaceIndexResponse`
- **Returns (raw)**: `ApiResult[CreatePlaceIndexResponse, CreatePlaceIndexErrorBody]`
- **Error**: `CreatePlaceIndexErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PlacesV0IndexesRequest` | `amazon_location_service/models/places_v0_indexes_request.py` |
| `PlacesV0IndexesRequestDict` | `amazon_location_service/models/places_v0_indexes_request.py` |
| `CreatePlaceIndexResponse` | `amazon_location_service/models/create_place_index_response.py` |
| `CreatePlaceIndexErrorBody` | `amazon_location_service/errors/create_place_index_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_location_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.places.delete_place_index

- **Route**: `DELETE /places/v0/indexes/{IndexName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_place_index(index_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`
- **Params**: `index_name` — path `IndexName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePlaceIndexErrorBody]`
- **Error**: `DeletePlaceIndexErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePlaceIndexErrorBody` | `amazon_location_service/errors/delete_place_index_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.places.describe_place_index

- **Route**: `GET /places/v0/indexes/{IndexName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_place_index(index_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`
- **Params**: `index_name` — path `IndexName`
- **Returns (parsed)**: `DescribePlaceIndexResponse`
- **Returns (raw)**: `ApiResult[DescribePlaceIndexResponse, DescribePlaceIndexErrorBody]`
- **Error**: `DescribePlaceIndexErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribePlaceIndexResponse` | `amazon_location_service/models/describe_place_index_response.py` |
| `DescribePlaceIndexErrorBody` | `amazon_location_service/errors/describe_place_index_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.places.get_place

- **Route**: `GET /places/v0/indexes/{IndexName}/places/{PlaceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_place(index_name: str, place_id: str, *, language: str | None = None, key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`, `place_id`
- **Params**: `index_name` — path `IndexName` · `place_id` — path `PlaceId` · `language` — query · `key` — query
- **Returns (parsed)**: `GetPlaceResponse`
- **Returns (raw)**: `ApiResult[GetPlaceResponse, GetPlaceErrorBody]`
- **Error**: `GetPlaceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPlaceResponse` | `amazon_location_service/models/get_place_response.py` |
| `GetPlaceErrorBody` | `amazon_location_service/errors/get_place_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.places.get_place_amazon_location_service_places_api

- **Route**: `GET /v2/place/{PlaceId}`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_place_amazon_location_service_places_api(place_id: str, *, additional_features: list[AdditionalFeatureAmazonLocationServicePlacesApiOrStr] | None = None, language: str | None = None, political_view: str | None = None, intended_use: IntendedUseAmazonLocationServicePlacesApiOrStr | None = None, key: str | None = None, address_names_mode: AddressNamesModeAmazonLocationServicePlacesApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `place_id`
- **Params**: `place_id` — path `PlaceId` · `additional_features` — query `additional-features` · `language` — query · `political_view` — query `political-view` · `intended_use` — query `intended-use` · `key` — query · `address_names_mode` — query `address-names-mode`
- **Returns (parsed)**: `GeoPlacesGetPlaceResponse`
- **Returns (raw)**: `ApiResult[GeoPlacesGetPlaceResponse, GetPlaceAmazonLocationServicePlacesApiErrorBody]`
- **Error**: `GetPlaceAmazonLocationServicePlacesApiErrorBody` — **Case A (typed)**
- **Error arms**: `GeoPlacesValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AdditionalFeatureAmazonLocationServicePlacesApiOrStr` | `amazon_location_service/models/enums/additional_feature_amazon_location_service_places_api.py` |
| `IntendedUseAmazonLocationServicePlacesApiOrStr` | `amazon_location_service/models/enums/intended_use_amazon_location_service_places_api.py` |
| `AddressNamesModeAmazonLocationServicePlacesApiOrStr` | `amazon_location_service/models/enums/address_names_mode_amazon_location_service_places_api.py` |
| `GeoPlacesGetPlaceResponse` | `amazon_location_service/models/geo_places_get_place_response.py` |
| `GetPlaceAmazonLocationServicePlacesApiErrorBody` | `amazon_location_service/errors/get_place_amazon_location_service_places_api_error.py` |
| `GeoPlacesValidationException` | `amazon_location_service/models/geo_places_validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.places.list_place_indexes

- **Route**: `POST /places/v0/list-indexes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_place_indexes(*, body: PlacesV0ListIndexesRequest | PlacesV0ListIndexesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPlaceIndexesResponse`
- **Returns (raw)**: `ApiResult[ListPlaceIndexesResponse, ListPlaceIndexesErrorBody]`
- **Error**: `ListPlaceIndexesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PlacesV0ListIndexesRequest` | `amazon_location_service/models/places_v0_list_indexes_request.py` |
| `PlacesV0ListIndexesRequestDict` | `amazon_location_service/models/places_v0_list_indexes_request.py` |
| `ListPlaceIndexesResponse` | `amazon_location_service/models/list_place_indexes_response.py` |
| `ListPlaceIndexesErrorBody` | `amazon_location_service/errors/list_place_indexes_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.places.update_place_index

- **Route**: `PATCH /places/v0/indexes/{IndexName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_place_index(index_name: str, *, body: PlacesV0IndexesRequestUpdatePlaceIndex | PlacesV0IndexesRequestUpdatePlaceIndexDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`
- **Params**: `index_name` — path `IndexName` · `body` — JSON body
- **Returns (parsed)**: `UpdatePlaceIndexResponse`
- **Returns (raw)**: `ApiResult[UpdatePlaceIndexResponse, UpdatePlaceIndexErrorBody]`
- **Error**: `UpdatePlaceIndexErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PlacesV0IndexesRequestUpdatePlaceIndex` | `amazon_location_service/models/places_v0_indexes_request_update_place_index.py` |
| `PlacesV0IndexesRequestUpdatePlaceIndexDict` | `amazon_location_service/models/places_v0_indexes_request_update_place_index.py` |
| `UpdatePlaceIndexResponse` | `amazon_location_service/models/update_place_index_response.py` |
| `UpdatePlaceIndexErrorBody` | `amazon_location_service/errors/update_place_index_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

