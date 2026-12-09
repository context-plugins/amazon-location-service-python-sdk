<!-- Generated file — do not edit; regenerated with the SDK. -->

# Geofencing — operations

Accessor: `client.geofencing` · Source: `amazon_location_service/apis/geofencing.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.geofencing.create_geofence_collection

- **Route**: `POST /geofencing/v0/collections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_geofence_collection(*, body: GeofencingV0CollectionsRequest | GeofencingV0CollectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateGeofenceCollectionResponse`
- **Returns (raw)**: `ApiResult[CreateGeofenceCollectionResponse, CreateGeofenceCollectionErrorBody]`
- **Error**: `CreateGeofenceCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0CollectionsRequest` | `amazon_location_service/models/geofencing_v0_collections_request.py` |
| `GeofencingV0CollectionsRequestDict` | `amazon_location_service/models/geofencing_v0_collections_request.py` |
| `CreateGeofenceCollectionResponse` | `amazon_location_service/models/create_geofence_collection_response.py` |
| `CreateGeofenceCollectionErrorBody` | `amazon_location_service/errors/create_geofence_collection_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_location_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.geofencing.delete_geofence_collection

- **Route**: `DELETE /geofencing/v0/collections/{CollectionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_geofence_collection(collection_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`
- **Params**: `collection_name` — path `CollectionName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteGeofenceCollectionErrorBody]`
- **Error**: `DeleteGeofenceCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGeofenceCollectionErrorBody` | `amazon_location_service/errors/delete_geofence_collection_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.geofencing.describe_geofence_collection

- **Route**: `GET /geofencing/v0/collections/{CollectionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_geofence_collection(collection_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`
- **Params**: `collection_name` — path `CollectionName`
- **Returns (parsed)**: `DescribeGeofenceCollectionResponse`
- **Returns (raw)**: `ApiResult[DescribeGeofenceCollectionResponse, DescribeGeofenceCollectionErrorBody]`
- **Error**: `DescribeGeofenceCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeGeofenceCollectionResponse` | `amazon_location_service/models/describe_geofence_collection_response.py` |
| `DescribeGeofenceCollectionErrorBody` | `amazon_location_service/errors/describe_geofence_collection_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.geofencing.list_geofence_collections

- **Route**: `POST /geofencing/v0/list-collections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_geofence_collections(*, body: GeofencingV0ListCollectionsRequest | GeofencingV0ListCollectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListGeofenceCollectionsResponse`
- **Returns (raw)**: `ApiResult[ListGeofenceCollectionsResponse, ListGeofenceCollectionsErrorBody]`
- **Error**: `ListGeofenceCollectionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0ListCollectionsRequest` | `amazon_location_service/models/geofencing_v0_list_collections_request.py` |
| `GeofencingV0ListCollectionsRequestDict` | `amazon_location_service/models/geofencing_v0_list_collections_request.py` |
| `ListGeofenceCollectionsResponse` | `amazon_location_service/models/list_geofence_collections_response.py` |
| `ListGeofenceCollectionsErrorBody` | `amazon_location_service/errors/list_geofence_collections_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.geofencing.update_geofence_collection

- **Route**: `PATCH /geofencing/v0/collections/{CollectionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_geofence_collection(collection_name: str, *, body: GeofencingV0CollectionsRequestUpdateGeofenceCollection | GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`
- **Params**: `collection_name` — path `CollectionName` · `body` — JSON body
- **Returns (parsed)**: `UpdateGeofenceCollectionResponse`
- **Returns (raw)**: `ApiResult[UpdateGeofenceCollectionResponse, UpdateGeofenceCollectionErrorBody]`
- **Error**: `UpdateGeofenceCollectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0CollectionsRequestUpdateGeofenceCollection` | `amazon_location_service/models/geofencing_v0_collections_request_update_geofence_collection.py` |
| `GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict` | `amazon_location_service/models/geofencing_v0_collections_request_update_geofence_collection.py` |
| `UpdateGeofenceCollectionResponse` | `amazon_location_service/models/update_geofence_collection_response.py` |
| `UpdateGeofenceCollectionErrorBody` | `amazon_location_service/errors/update_geofence_collection_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

