<!-- Generated file — do not edit; regenerated with the SDK. -->

# Positions — operations

Accessor: `client.positions` · Source: `amazon_location_service/apis/positions.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.positions.batch_evaluate_geofences

- **Route**: `POST /geofencing/v0/collections/{CollectionName}/positions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_evaluate_geofences(collection_name: str, *, body: GeofencingV0CollectionsPositionsRequest | GeofencingV0CollectionsPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `collection_name`
- **Params**: `collection_name` — path `CollectionName` · `body` — JSON body
- **Returns (parsed)**: `BatchEvaluateGeofencesResponse`
- **Returns (raw)**: `ApiResult[BatchEvaluateGeofencesResponse, BatchEvaluateGeofencesErrorBody]`
- **Error**: `BatchEvaluateGeofencesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GeofencingV0CollectionsPositionsRequest` | `amazon_location_service/models/geofencing_v0_collections_positions_request.py` |
| `GeofencingV0CollectionsPositionsRequestDict` | `amazon_location_service/models/geofencing_v0_collections_positions_request.py` |
| `BatchEvaluateGeofencesResponse` | `amazon_location_service/models/batch_evaluate_geofences_response.py` |
| `BatchEvaluateGeofencesErrorBody` | `amazon_location_service/errors/batch_evaluate_geofences_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.positions.batch_update_device_position2

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/positions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_update_device_position2(tracker_name: str, *, body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `BatchUpdateDevicePositionResponse`
- **Returns (raw)**: `ApiResult[BatchUpdateDevicePositionResponse, BatchUpdateDevicePosition2ErrorBody]`
- **Error**: `BatchUpdateDevicePosition2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersPositionsRequest` | `amazon_location_service/models/tracking_v0_trackers_positions_request.py` |
| `TrackingV0TrackersPositionsRequestDict` | `amazon_location_service/models/tracking_v0_trackers_positions_request.py` |
| `BatchUpdateDevicePositionResponse` | `amazon_location_service/models/batch_update_device_position_response.py` |
| `BatchUpdateDevicePosition2ErrorBody` | `amazon_location_service/errors/batch_update_device_position2_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.positions.get_device_position

- **Route**: `GET /tracking/v0/trackers/{TrackerName}/devices/{DeviceId}/positions/latest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_device_position(tracker_name: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`, `device_id`
- **Params**: `tracker_name` — path `TrackerName` · `device_id` — path `DeviceId`
- **Returns (parsed)**: `GetDevicePositionResponse`
- **Returns (raw)**: `ApiResult[GetDevicePositionResponse, GetDevicePositionErrorBody]`
- **Error**: `GetDevicePositionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDevicePositionResponse` | `amazon_location_service/models/get_device_position_response.py` |
| `GetDevicePositionErrorBody` | `amazon_location_service/errors/get_device_position_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

### client.positions.verify_device_position

- **Route**: `POST /tracking/v0/trackers/{TrackerName}/positions/verify`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def verify_device_position(tracker_name: str, *, body: TrackingV0TrackersPositionsVerifyRequest | TrackingV0TrackersPositionsVerifyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `tracker_name`
- **Params**: `tracker_name` — path `TrackerName` · `body` — JSON body
- **Returns (parsed)**: `VerifyDevicePositionResponse`
- **Returns (raw)**: `ApiResult[VerifyDevicePositionResponse, VerifyDevicePositionErrorBody]`
- **Error**: `VerifyDevicePositionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrackingV0TrackersPositionsVerifyRequest` | `amazon_location_service/models/tracking_v0_trackers_positions_verify_request.py` |
| `TrackingV0TrackersPositionsVerifyRequestDict` | `amazon_location_service/models/tracking_v0_trackers_positions_verify_request.py` |
| `VerifyDevicePositionResponse` | `amazon_location_service/models/verify_device_position_response.py` |
| `VerifyDevicePositionErrorBody` | `amazon_location_service/errors/verify_device_position_error.py` |
| `ValidationException` | `amazon_location_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_location_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_location_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_location_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_location_service/models/internal_server_exception.py` |

