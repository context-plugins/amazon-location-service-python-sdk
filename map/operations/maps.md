<!-- Generated file — do not edit; regenerated with the SDK. -->

# Maps — operations

Accessor: `client.maps` · Source: `amazon_location_service/apis/maps.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.maps.batch_update_device_position

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/positions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_update_device_position(tracker_name: str, *, body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `BatchUpdateDevicePositionResponse`
- **Returns (raw)**: `ApiResult[BatchUpdateDevicePositionResponse, BatchUpdateDevicePositionErrorBody]`
- **Error**: `BatchUpdateDevicePositionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersPositionsRequest` | `amazon_location_service/models/tracking_v0_trackers_positions_request.py` |
| `TrackingV0TrackersPositionsRequestDict` | `amazon_location_service/models/tracking_v0_trackers_positions_request.py` |
| `BatchUpdateDevicePositionResponse` | `amazon_location_service/models/batch_update_device_position_response.py` |
| `BatchUpdateDevicePositionErrorBody` | `amazon_location_service/errors/batch_update_device_position_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.maps.create_map

- **Route**: `POST /maps/v0/maps`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_map(*, body: MapsV0MapsRequest | MapsV0MapsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMapResponse`
- **Returns (raw)**: `ApiResult[CreateMapResponse, CreateMapErrorBody]`
- **Error**: `CreateMapErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MapsV0MapsRequest` | `amazon_location_service/models/maps_v0_maps_request.py` |
| `MapsV0MapsRequestDict` | `amazon_location_service/models/maps_v0_maps_request.py` |
| `CreateMapResponse` | `amazon_location_service/models/create_map_response.py` |
| `CreateMapErrorBody` | `amazon_location_service/errors/create_map_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_location_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.maps.create_tracker

- **Route**: `POST /tracking/v0/trackers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_tracker(*, body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateTrackerResponse`
- **Returns (raw)**: `ApiResult[CreateTrackerResponse, CreateTrackerErrorBody]`
- **Error**: `CreateTrackerErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersRequest` | `amazon_location_service/models/tracking_v0_trackers_request.py` |
| `TrackingV0TrackersRequestDict` | `amazon_location_service/models/tracking_v0_trackers_request.py` |
| `CreateTrackerResponse` | `amazon_location_service/models/create_tracker_response.py` |
| `CreateTrackerErrorBody` | `amazon_location_service/errors/create_tracker_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_location_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_location_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.maps.delete_map

- **Route**: `DELETE /maps/v0/maps/{MapName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_map(map_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `map_name`
- **Params**: `map_name` — path `MapName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMapErrorBody]`
- **Error**: `DeleteMapErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMapErrorBody` | `amazon_location_service/errors/delete_map_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.maps.describe_map

- **Route**: `GET /maps/v0/maps/{MapName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_map(map_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `map_name`
- **Params**: `map_name` — path `MapName`
- **Returns (parsed)**: `DescribeMapResponse`
- **Returns (raw)**: `ApiResult[DescribeMapResponse, DescribeMapErrorBody]`
- **Error**: `DescribeMapErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeMapResponse` | `amazon_location_service/models/describe_map_response.py` |
| `DescribeMapErrorBody` | `amazon_location_service/errors/describe_map_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.maps.list_maps

- **Route**: `POST /maps/v0/list-maps`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_maps(*, body: MapsV0ListMapsRequest | MapsV0ListMapsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListMapsResponse`
- **Returns (raw)**: `ApiResult[ListMapsResponse, ListMapsErrorBody]`
- **Error**: `ListMapsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MapsV0ListMapsRequest` | `amazon_location_service/models/maps_v0_list_maps_request.py` |
| `MapsV0ListMapsRequestDict` | `amazon_location_service/models/maps_v0_list_maps_request.py` |
| `ListMapsResponse` | `amazon_location_service/models/list_maps_response.py` |
| `ListMapsErrorBody` | `amazon_location_service/errors/list_maps_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.maps.list_trackers

- **Route**: `POST /tracking/v0/list-trackers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_trackers(*, body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTrackersResponse`
- **Returns (raw)**: `ApiResult[ListTrackersResponse, ListTrackersErrorBody]`
- **Error**: `ListTrackersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0ListTrackersRequest` | `amazon_location_service/models/tracking_v0_list_trackers_request.py` |
| `TrackingV0ListTrackersRequestDict` | `amazon_location_service/models/tracking_v0_list_trackers_request.py` |
| `ListTrackersResponse` | `amazon_location_service/models/list_trackers_response.py` |
| `ListTrackersErrorBody` | `amazon_location_service/errors/list_trackers_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.maps.search_place_index_for_text

- **Route**: `POST /places/v0/indexes/{IndexName}/search/text`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_place_index_for_text(index_name: str, *, key: str | None = None, body: PlacesV0IndexesSearchTextRequest | PlacesV0IndexesSearchTextRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`
- **Params**: `index_name` — path `IndexName` · `key` — query · `body` — JSON body
- **Returns (parsed)**: `SearchPlaceIndexForTextResponse`
- **Returns (raw)**: `ApiResult[SearchPlaceIndexForTextResponse, SearchPlaceIndexForTextErrorBody]`
- **Error**: `SearchPlaceIndexForTextErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PlacesV0IndexesSearchTextRequest` | `amazon_location_service/models/places_v0_indexes_search_text_request.py` |
| `PlacesV0IndexesSearchTextRequestDict` | `amazon_location_service/models/places_v0_indexes_search_text_request.py` |
| `SearchPlaceIndexForTextResponse` | `amazon_location_service/models/search_place_index_for_text_response.py` |
| `SearchPlaceIndexForTextErrorBody` | `amazon_location_service/errors/search_place_index_for_text_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.maps.update_map

- **Route**: `PATCH /maps/v0/maps/{MapName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_map(map_name: str, *, body: MapsV0MapsRequestUpdateMap | MapsV0MapsRequestUpdateMapDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `map_name`
- **Params**: `map_name` — path `MapName` · `body` — JSON body
- **Returns (parsed)**: `UpdateMapResponse`
- **Returns (raw)**: `ApiResult[UpdateMapResponse, UpdateMapErrorBody]`
- **Error**: `UpdateMapErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MapsV0MapsRequestUpdateMap` | `amazon_location_service/models/maps_v0_maps_request_update_map.py` |
| `MapsV0MapsRequestUpdateMapDict` | `amazon_location_service/models/maps_v0_maps_request_update_map.py` |
| `UpdateMapResponse` | `amazon_location_service/models/update_map_response.py` |
| `UpdateMapErrorBody` | `amazon_location_service/errors/update_map_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

