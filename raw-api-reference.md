# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonLocationServiceClient](amazon_location_service/client.py)

## Geofencing

> Source: [Geofencing](amazon_location_service/apis/geofencing.py)

<details>
<summary><code>def create_geofence_collection(*, body: GeofencingV0CollectionsRequest | GeofencingV0CollectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGeofenceCollectionResponse, CreateGeofenceCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a geofence collection, which manages and stores geofences.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.geofencing.with_raw_response.create_geofence_collection()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGeofenceCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGeofenceCollectionErrorBody
```

**Async**

```python
result = await async_client.geofencing.with_raw_response.create_geofence_collection()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGeofenceCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGeofenceCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GeofencingV0CollectionsRequest](amazon_location_service/models/geofencing_v0_collections_request.py) \| [GeofencingV0CollectionsRequestDict](amazon_location_service/models/geofencing_v0_collections_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CreateGeofenceCollectionResponse](amazon_location_service/models/create_geofence_collection_response.py), [CreateGeofenceCollectionErrorBody](amazon_location_service/errors/create_geofence_collection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGeofenceCollectionResponse](amazon_location_service/models/create_geofence_collection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGeofenceCollectionErrorBody](amazon_location_service/errors/create_geofence_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_location_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_geofence_collection(collection_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteGeofenceCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a geofence collection from your Amazon Web Services account. This operation deletes the resource permanently. If the geofence collection is the target of a tracker resource, the devices will no longer be monitored.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.geofencing.with_raw_response.delete_geofence_collection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGeofenceCollectionErrorBody
```

**Async**

```python
result = await async_client.geofencing.with_raw_response.delete_geofence_collection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGeofenceCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The name of the geofence collection to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteGeofenceCollectionErrorBody](amazon_location_service/errors/delete_geofence_collection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGeofenceCollectionErrorBody](amazon_location_service/errors/delete_geofence_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_geofence_collection(collection_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeGeofenceCollectionResponse, DescribeGeofenceCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the geofence collection details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.geofencing.with_raw_response.describe_geofence_collection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeGeofenceCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGeofenceCollectionErrorBody
```

**Async**

```python
result = await async_client.geofencing.with_raw_response.describe_geofence_collection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeGeofenceCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGeofenceCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The name of the geofence collection. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[DescribeGeofenceCollectionResponse](amazon_location_service/models/describe_geofence_collection_response.py), [DescribeGeofenceCollectionErrorBody](amazon_location_service/errors/describe_geofence_collection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeGeofenceCollectionResponse](amazon_location_service/models/describe_geofence_collection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeGeofenceCollectionErrorBody](amazon_location_service/errors/describe_geofence_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_geofence_collections(*, body: GeofencingV0ListCollectionsRequest | GeofencingV0ListCollectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGeofenceCollectionsResponse, ListGeofenceCollectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists geofence collections in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.geofencing.with_raw_response.list_geofence_collections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGeofenceCollectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGeofenceCollectionsErrorBody
```

**Async**

```python
result = await async_client.geofencing.with_raw_response.list_geofence_collections()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGeofenceCollectionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGeofenceCollectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GeofencingV0ListCollectionsRequest](amazon_location_service/models/geofencing_v0_list_collections_request.py) \| [GeofencingV0ListCollectionsRequestDict](amazon_location_service/models/geofencing_v0_list_collections_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListGeofenceCollectionsResponse](amazon_location_service/models/list_geofence_collections_response.py), [ListGeofenceCollectionsErrorBody](amazon_location_service/errors/list_geofence_collections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGeofenceCollectionsResponse](amazon_location_service/models/list_geofence_collections_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGeofenceCollectionsErrorBody](amazon_location_service/errors/list_geofence_collections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_geofence_collection(collection_name: str, *, body: GeofencingV0CollectionsRequestUpdateGeofenceCollection | GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateGeofenceCollectionResponse, UpdateGeofenceCollectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified properties of a given geofence collection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.geofencing.with_raw_response.update_geofence_collection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGeofenceCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGeofenceCollectionErrorBody
```

**Async**

```python
result = await async_client.geofencing.with_raw_response.update_geofence_collection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGeofenceCollectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGeofenceCollectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The name of the geofence collection to update. |
| <code>body</code> | <code>[GeofencingV0CollectionsRequestUpdateGeofenceCollection](amazon_location_service/models/geofencing_v0_collections_request_update_geofence_collection.py) \| [GeofencingV0CollectionsRequestUpdateGeofenceCollectionDict](amazon_location_service/models/geofencing_v0_collections_request_update_geofence_collection.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[UpdateGeofenceCollectionResponse](amazon_location_service/models/update_geofence_collection_response.py), [UpdateGeofenceCollectionErrorBody](amazon_location_service/errors/update_geofence_collection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateGeofenceCollectionResponse](amazon_location_service/models/update_geofence_collection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGeofenceCollectionErrorBody](amazon_location_service/errors/update_geofence_collection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Maps

> Source: [Maps](amazon_location_service/apis/maps.py)

<details>
<summary><code>def batch_update_device_position(tracker_name: str, *, body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchUpdateDevicePositionResponse, BatchUpdateDevicePositionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads position update data for one or more devices to a tracker resource (up to 10 devices per batch). Amazon Location uses the data when it reports the last known device position and position history. Amazon Location retains location data for 30 days. Position updates are handled based on the PositionFiltering property of the tracker. When PositionFiltering is set to TimeBased, updates are evaluated against linked geofence collections, and location data is stored at a maximum of one position per 30 second interval. If your update frequency is more often than every 30 seconds, only one update per 30 seconds is stored for each unique device ID. When PositionFiltering is set to DistanceBased filtering, location data is stored and evaluated against linked geofence collections only if the device has moved more than 30 m (98.4 ft). When PositionFiltering is set to AccuracyBased filtering, location data is stored and evaluated against linked geofence collections only if the device has moved more than the measured accuracy. For example, if two consecutive updates from a device have a horizontal accuracy of 5 m and 10 m, the second update is neither stored or evaluated if the device has

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.batch_update_device_position("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateDevicePositionErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.batch_update_device_position("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateDevicePositionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource to update. |
| <code>body</code> | <code>[TrackingV0TrackersPositionsRequest](amazon_location_service/models/tracking_v0_trackers_positions_request.py) \| [TrackingV0TrackersPositionsRequestDict](amazon_location_service/models/tracking_v0_trackers_positions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[BatchUpdateDevicePositionResponse](amazon_location_service/models/batch_update_device_position_response.py), [BatchUpdateDevicePositionErrorBody](amazon_location_service/errors/batch_update_device_position_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchUpdateDevicePositionResponse](amazon_location_service/models/batch_update_device_position_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchUpdateDevicePositionErrorBody](amazon_location_service/errors/batch_update_device_position_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_map(*, body: MapsV0MapsRequest | MapsV0MapsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMapResponse, CreateMapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps API V2 unless you require Grab data. CreateMap is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2 has a simplified interface that can be used without creating or managing map resources. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Creates a map resource in your Amazon Web Services account, which provides map tiles of different styles sourced from global location data providers. If your application is tracking or routing assets you use in your business, such as delivery vehicles or employees, you must not use Esri as your geolocation provider. See section 82 of the Amazon Web Services service terms for more details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.create_map()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMapErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.create_map()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MapsV0MapsRequest](amazon_location_service/models/maps_v0_maps_request.py) \| [MapsV0MapsRequestDict](amazon_location_service/models/maps_v0_maps_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CreateMapResponse](amazon_location_service/models/create_map_response.py), [CreateMapErrorBody](amazon_location_service/errors/create_map_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMapResponse](amazon_location_service/models/create_map_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMapErrorBody](amazon_location_service/errors/create_map_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_location_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_tracker(*, body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateTrackerResponse, CreateTrackerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and historical location of devices.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.create_tracker()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTrackerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrackerErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.create_tracker()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTrackerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrackerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TrackingV0TrackersRequest](amazon_location_service/models/tracking_v0_trackers_request.py) \| [TrackingV0TrackersRequestDict](amazon_location_service/models/tracking_v0_trackers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CreateTrackerResponse](amazon_location_service/models/create_tracker_response.py), [CreateTrackerErrorBody](amazon_location_service/errors/create_tracker_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateTrackerResponse](amazon_location_service/models/create_tracker_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTrackerErrorBody](amazon_location_service/errors/create_tracker_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_location_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_map(map_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteMapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps API V2 unless you require Grab data. DeleteMap is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2 has a simplified interface that can be used without creating or managing map resources. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Deletes a map resource from your Amazon Web Services account. This operation deletes the resource permanently. If the map is being used in an application, the map may not render.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.delete_map("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMapErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.delete_map("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>map_name</code> | <code>str</code> | The name of the map resource to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteMapErrorBody](amazon_location_service/errors/delete_map_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMapErrorBody](amazon_location_service/errors/delete_map_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_map(map_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeMapResponse, DescribeMapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps API V2 unless you require Grab data. DescribeMap is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2 has a simplified interface that can be used without creating or managing map resources. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves the map resource details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.describe_map("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMapErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.describe_map("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>map_name</code> | <code>str</code> | The name of the map resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[DescribeMapResponse](amazon_location_service/models/describe_map_response.py), [DescribeMapErrorBody](amazon_location_service/errors/describe_map_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeMapResponse](amazon_location_service/models/describe_map_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeMapErrorBody](amazon_location_service/errors/describe_map_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_maps(*, body: MapsV0ListMapsRequest | MapsV0ListMapsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMapsResponse, ListMapsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps API V2 unless you require Grab data. ListMaps is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2 has a simplified interface that can be used without creating or managing map resources. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Lists map resources in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.list_maps()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMapsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMapsErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.list_maps()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMapsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMapsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MapsV0ListMapsRequest](amazon_location_service/models/maps_v0_list_maps_request.py) \| [MapsV0ListMapsRequestDict](amazon_location_service/models/maps_v0_list_maps_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListMapsResponse](amazon_location_service/models/list_maps_response.py), [ListMapsErrorBody](amazon_location_service/errors/list_maps_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMapsResponse](amazon_location_service/models/list_maps_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMapsErrorBody](amazon_location_service/errors/list_maps_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_trackers(*, body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTrackersResponse, ListTrackersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists tracker resources in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.list_trackers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrackersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrackersErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.list_trackers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrackersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrackersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TrackingV0ListTrackersRequest](amazon_location_service/models/tracking_v0_list_trackers_request.py) \| [TrackingV0ListTrackersRequestDict](amazon_location_service/models/tracking_v0_list_trackers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListTrackersResponse](amazon_location_service/models/list_trackers_response.py), [ListTrackersErrorBody](amazon_location_service/errors/list_trackers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTrackersResponse](amazon_location_service/models/list_trackers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTrackersErrorBody](amazon_location_service/errors/list_trackers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_place_index_for_text(index_name: str, *, key: str | None = None, body: PlacesV0IndexesSearchTextRequest | PlacesV0IndexesSearchTextRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchPlaceIndexForTextResponse, SearchPlaceIndexForTextErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Geocode or SearchText unless you require Grab data. SearchPlaceIndexForText is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 Geocode operation gives better results in the address geocoding use case, while the version 2 SearchText operation gives better results when searching for businesses and points of interest. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Geocodes free-form text, such as an address, name, city, or region to allow you to search for Places or points of interest. Optional parameters let you narrow your search results by bounding box or country, or bias your search toward a specific position on the globe. You can search for places near a given position using BiasPosition, or filter results within a bo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.search_place_index_for_text("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchPlaceIndexForTextResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchPlaceIndexForTextErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.search_place_index_for_text("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchPlaceIndexForTextResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchPlaceIndexForTextErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>index_name</code> | <code>str</code> | The name of the place index resource you want to use for the search. |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PlacesV0IndexesSearchTextRequest](amazon_location_service/models/places_v0_indexes_search_text_request.py) \| [PlacesV0IndexesSearchTextRequestDict](amazon_location_service/models/places_v0_indexes_search_text_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[SearchPlaceIndexForTextResponse](amazon_location_service/models/search_place_index_for_text_response.py), [SearchPlaceIndexForTextErrorBody](amazon_location_service/errors/search_place_index_for_text_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchPlaceIndexForTextResponse](amazon_location_service/models/search_place_index_for_text_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchPlaceIndexForTextErrorBody](amazon_location_service/errors/search_place_index_for_text_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_map(map_name: str, *, body: MapsV0MapsRequestUpdateMap | MapsV0MapsRequestUpdateMapDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateMapResponse, UpdateMapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps API V2 unless you require Grab data. UpdateMap is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2 has a simplified interface that can be used without creating or managing map resources. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Updates the specified properties of a given map resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.maps.with_raw_response.update_map("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMapErrorBody
```

**Async**

```python
result = await async_client.maps.with_raw_response.update_map("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>map_name</code> | <code>str</code> | The name of the map resource to update. |
| <code>body</code> | <code>[MapsV0MapsRequestUpdateMap](amazon_location_service/models/maps_v0_maps_request_update_map.py) \| [MapsV0MapsRequestUpdateMapDict](amazon_location_service/models/maps_v0_maps_request_update_map.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[UpdateMapResponse](amazon_location_service/models/update_map_response.py), [UpdateMapErrorBody](amazon_location_service/errors/update_map_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateMapResponse](amazon_location_service/models/update_map_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMapErrorBody](amazon_location_service/errors/update_map_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Metadata

> Source: [Metadata](amazon_location_service/apis/metadata.py)

<details>
<summary><code>def cancel_job(*, body: MetadataV0JobsCancelJobRequest | MetadataV0JobsCancelJobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelJobResponse, CancelJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CancelJob cancels a job that is currently running or pending. If the job is already in a terminal state (Completed, Failed, or Cancelled), the operation returns successfully with the current status. For more information, see Job concepts in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.cancel_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelJobErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.cancel_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MetadataV0JobsCancelJobRequest](amazon_location_service/models/metadata_v0_jobs_cancel_job_request.py) \| [MetadataV0JobsCancelJobRequestDict](amazon_location_service/models/metadata_v0_jobs_cancel_job_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CancelJobResponse](amazon_location_service/models/cancel_job_response.py), [CancelJobErrorBody](amazon_location_service/errors/cancel_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelJobResponse](amazon_location_service/models/cancel_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelJobErrorBody](amazon_location_service/errors/cancel_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_key(*, body: MetadataV0KeysRequest | MetadataV0KeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateKeyResponse, CreateKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an API key resource in your Amazon Web Services account, which lets you grant actions for Amazon Location resources to the API key bearer. For more information, see Use API keys to authenticate in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.create_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeyErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.create_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MetadataV0KeysRequest](amazon_location_service/models/metadata_v0_keys_request.py) \| [MetadataV0KeysRequestDict](amazon_location_service/models/metadata_v0_keys_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CreateKeyResponse](amazon_location_service/models/create_key_response.py), [CreateKeyErrorBody](amazon_location_service/errors/create_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateKeyResponse](amazon_location_service/models/create_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateKeyErrorBody](amazon_location_service/errors/create_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_location_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_key(key_name: str, *, force_delete: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified API key. The API key must have been deactivated more than 90 days previously. For more information, see Use API keys to authenticate in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.delete_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteKeyErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.delete_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key_name</code> | <code>str</code> | The name of the API key to delete. |
| <code>force_delete</code> | <code>bool \| None</code> | ForceDelete bypasses an API key's expiry conditions and deletes the key. Set the parameter true to delete the key or to false to not preemptively delete the API key. Valid values: true, or false. Required: No This action is irreversible. Only use ForceDelete if you are certain the key is no longer in use.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteKeyErrorBody](amazon_location_service/errors/delete_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteKeyErrorBody](amazon_location_service/errors/delete_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_key(key_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeKeyResponse, DescribeKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the API key resource details. For more information, see Use API keys to authenticate in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.describe_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeKeyErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.describe_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key_name</code> | <code>str</code> | The name of the API key resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[DescribeKeyResponse](amazon_location_service/models/describe_key_response.py), [DescribeKeyErrorBody](amazon_location_service/errors/describe_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeKeyResponse](amazon_location_service/models/describe_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeKeyErrorBody](amazon_location_service/errors/describe_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job(job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetJobResponse, GetJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

GetJob retrieves detailed information about a specific job, including its current status, configuration, and error information if the job failed. For more information, see Job concepts in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.get_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.get_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier of the job to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetJobResponse](amazon_location_service/models/get_job_response.py), [GetJobErrorBody](amazon_location_service/errors/get_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetJobResponse](amazon_location_service/models/get_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetJobErrorBody](amazon_location_service/errors/get_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_jobs(*, body: MetadataV0JobsListJobsRequest | MetadataV0JobsListJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListJobsResponse, ListJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

ListJobs retrieves a list of jobs with optional filtering and pagination support. For more information, see Job concepts in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.list_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.list_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MetadataV0JobsListJobsRequest](amazon_location_service/models/metadata_v0_jobs_list_jobs_request.py) \| [MetadataV0JobsListJobsRequestDict](amazon_location_service/models/metadata_v0_jobs_list_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListJobsResponse](amazon_location_service/models/list_jobs_response.py), [ListJobsErrorBody](amazon_location_service/errors/list_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListJobsResponse](amazon_location_service/models/list_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListJobsErrorBody](amazon_location_service/errors/list_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_keys(*, body: MetadataV0ListKeysRequest | MetadataV0ListKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListKeysResponse, ListKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists API key resources in your Amazon Web Services account. For more information, see Use API keys to authenticate in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.list_keys()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeysErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.list_keys()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MetadataV0ListKeysRequest](amazon_location_service/models/metadata_v0_list_keys_request.py) \| [MetadataV0ListKeysRequestDict](amazon_location_service/models/metadata_v0_list_keys_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListKeysResponse](amazon_location_service/models/list_keys_response.py), [ListKeysErrorBody](amazon_location_service/errors/list_keys_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListKeysResponse](amazon_location_service/models/list_keys_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListKeysErrorBody](amazon_location_service/errors/list_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_job(*, body: MetadataV0JobsRequest | MetadataV0JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartJobResponse, StartJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

StartJob starts a new asynchronous bulk processing job. You specify the input data location in Amazon S3, the action to perform, and the output location where results are written. For more information, see Job concepts in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.start_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartJobErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.start_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MetadataV0JobsRequest](amazon_location_service/models/metadata_v0_jobs_request.py) \| [MetadataV0JobsRequestDict](amazon_location_service/models/metadata_v0_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[StartJobResponse](amazon_location_service/models/start_job_response.py), [StartJobErrorBody](amazon_location_service/errors/start_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartJobResponse](amazon_location_service/models/start_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartJobErrorBody](amazon_location_service/errors/start_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_key(key_name: str, *, body: MetadataV0KeysRequestUpdateKey | MetadataV0KeysRequestUpdateKeyDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateKeyResponse, UpdateKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified properties of a given API key resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata.with_raw_response.update_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateKeyErrorBody
```

**Async**

```python
result = await async_client.metadata.with_raw_response.update_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key_name</code> | <code>str</code> | The name of the API key resource to update. |
| <code>body</code> | <code>[MetadataV0KeysRequestUpdateKey](amazon_location_service/models/metadata_v0_keys_request_update_key.py) \| [MetadataV0KeysRequestUpdateKeyDict](amazon_location_service/models/metadata_v0_keys_request_update_key.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[UpdateKeyResponse](amazon_location_service/models/update_key_response.py), [UpdateKeyErrorBody](amazon_location_service/errors/update_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateKeyResponse](amazon_location_service/models/update_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateKeyErrorBody](amazon_location_service/errors/update_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_location_service/apis/operations.py)

<details>
<summary><code>def associate_tracker_consumer(tracker_name: str, *, body: TrackingV0TrackersConsumersRequest | TrackingV0TrackersConsumersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AssociateTrackerConsumerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an association between a geofence collection and a tracker resource. This allows the tracker resource to communicate location data to the linked geofence collection. You can associate up to five geofence collections to each tracker resource. Currently not supported — Cross-account configurations, such as creating associations between a tracker resource in one account and a geofence collection in another account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_tracker_consumer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateTrackerConsumerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_tracker_consumer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateTrackerConsumerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource to be associated with a geofence collection. |
| <code>body</code> | <code>[TrackingV0TrackersConsumersRequest](amazon_location_service/models/tracking_v0_trackers_consumers_request.py) \| [TrackingV0TrackersConsumersRequestDict](amazon_location_service/models/tracking_v0_trackers_consumers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [AssociateTrackerConsumerErrorBody](amazon_location_service/errors/associate_tracker_consumer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AssociateTrackerConsumerErrorBody](amazon_location_service/errors/associate_tracker_consumer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_location_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def autocomplete(*, key: str | None = None, body: V2AutocompleteRequest | V2AutocompleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AutocompleteResponse, AutocompleteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Autocomplete completes potential places and addresses as the user types, based on the partial input. The API enhances the efficiency and accuracy of address by completing query based on a few entered keystrokes. It helps you by completing partial queries with valid address completion. Also, the API supports the filtering of results based on geographic location, country, or specific place types, and can be tailored using optional parameters like language and political views. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more information, see Autocomplete in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.autocomplete()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AutocompleteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AutocompleteErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.autocomplete()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AutocompleteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AutocompleteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2AutocompleteRequest](amazon_location_service/models/v2_autocomplete_request.py) \| [V2AutocompleteRequestDict](amazon_location_service/models/v2_autocomplete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[AutocompleteResponse](amazon_location_service/models/autocomplete_response.py), [AutocompleteErrorBody](amazon_location_service/errors/autocomplete_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AutocompleteResponse](amazon_location_service/models/autocomplete_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AutocompleteErrorBody](amazon_location_service/errors/autocomplete_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoPlacesValidationException](amazon_location_service/models/geo_places_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_device_position_history(tracker_name: str, *, body: TrackingV0TrackersDeletePositionsRequest | TrackingV0TrackersDeletePositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDeleteDevicePositionHistoryResponse, BatchDeleteDevicePositionHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the position history of one or more devices from a tracker resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_delete_device_position_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteDevicePositionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteDevicePositionHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_delete_device_position_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteDevicePositionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteDevicePositionHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource to delete the device position history from. |
| <code>body</code> | <code>[TrackingV0TrackersDeletePositionsRequest](amazon_location_service/models/tracking_v0_trackers_delete_positions_request.py) \| [TrackingV0TrackersDeletePositionsRequestDict](amazon_location_service/models/tracking_v0_trackers_delete_positions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[BatchDeleteDevicePositionHistoryResponse](amazon_location_service/models/batch_delete_device_position_history_response.py), [BatchDeleteDevicePositionHistoryErrorBody](amazon_location_service/errors/batch_delete_device_position_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDeleteDevicePositionHistoryResponse](amazon_location_service/models/batch_delete_device_position_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDeleteDevicePositionHistoryErrorBody](amazon_location_service/errors/batch_delete_device_position_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_geofence(collection_name: str, *, body: GeofencingV0CollectionsDeleteGeofencesRequest | GeofencingV0CollectionsDeleteGeofencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDeleteGeofenceResponse, BatchDeleteGeofenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a batch of geofences from a geofence collection. This operation deletes the resource permanently.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_delete_geofence("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteGeofenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteGeofenceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_delete_geofence("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteGeofenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteGeofenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The geofence collection storing the geofences to be deleted. |
| <code>body</code> | <code>[GeofencingV0CollectionsDeleteGeofencesRequest](amazon_location_service/models/geofencing_v0_collections_delete_geofences_request.py) \| [GeofencingV0CollectionsDeleteGeofencesRequestDict](amazon_location_service/models/geofencing_v0_collections_delete_geofences_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[BatchDeleteGeofenceResponse](amazon_location_service/models/batch_delete_geofence_response.py), [BatchDeleteGeofenceErrorBody](amazon_location_service/errors/batch_delete_geofence_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDeleteGeofenceResponse](amazon_location_service/models/batch_delete_geofence_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDeleteGeofenceErrorBody](amazon_location_service/errors/batch_delete_geofence_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_device_position(tracker_name: str, *, body: TrackingV0TrackersGetPositionsRequest | TrackingV0TrackersGetPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetDevicePositionResponse, BatchGetDevicePositionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the latest device positions for requested devices.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_device_position("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetDevicePositionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_device_position("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetDevicePositionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The tracker resource retrieving the device position. |
| <code>body</code> | <code>[TrackingV0TrackersGetPositionsRequest](amazon_location_service/models/tracking_v0_trackers_get_positions_request.py) \| [TrackingV0TrackersGetPositionsRequestDict](amazon_location_service/models/tracking_v0_trackers_get_positions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[BatchGetDevicePositionResponse](amazon_location_service/models/batch_get_device_position_response.py), [BatchGetDevicePositionErrorBody](amazon_location_service/errors/batch_get_device_position_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetDevicePositionResponse](amazon_location_service/models/batch_get_device_position_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetDevicePositionErrorBody](amazon_location_service/errors/batch_get_device_position_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_put_geofence(collection_name: str, *, body: GeofencingV0CollectionsPutGeofencesRequest | GeofencingV0CollectionsPutGeofencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchPutGeofenceResponse, BatchPutGeofenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A batch request for storing geofence geometries into a given geofence collection, or updates the geometry of an existing geofence if a geofence ID is included in the request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_put_geofence("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchPutGeofenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutGeofenceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_put_geofence("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchPutGeofenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutGeofenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The geofence collection storing the geofences. |
| <code>body</code> | <code>[GeofencingV0CollectionsPutGeofencesRequest](amazon_location_service/models/geofencing_v0_collections_put_geofences_request.py) \| [GeofencingV0CollectionsPutGeofencesRequestDict](amazon_location_service/models/geofencing_v0_collections_put_geofences_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[BatchPutGeofenceResponse](amazon_location_service/models/batch_put_geofence_response.py), [BatchPutGeofenceErrorBody](amazon_location_service/errors/batch_put_geofence_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchPutGeofenceResponse](amazon_location_service/models/batch_put_geofence_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchPutGeofenceErrorBody](amazon_location_service/errors/batch_put_geofence_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def calculate_isolines(*, key: str | None = None, body: V2IsolinesRequest | V2IsolinesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CalculateIsolinesResponse, CalculateIsolinesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Calculates areas that can be reached within specified time or distance thresholds from a given point. For example, you can use this operation to determine the area within a 30-minute drive of a store location, find neighborhoods within walking distance of a school, or identify delivery zones based on drive time. Isolines (also known as isochrones for time-based calculations) are useful for various applications including: Service area visualization - Show customers the area you can serve within promised delivery times Site selection - Analyze potential business locations based on population within travel distance Site selection - Determine areas that can be reached within specified response times Route preferences such as avoiding toll roads or ferries are treated as preferences rather than absolute restrictions. If a viable route cannot be calculated while honoring all preferences, some may be ignored. For more information, see Calculate isolines in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.calculate_isolines()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalculateIsolinesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateIsolinesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.calculate_isolines()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalculateIsolinesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateIsolinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | An Amazon Location Service API Key with access to this action. If omitted, the request must be signed using Signature Version 4.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2IsolinesRequest](amazon_location_service/models/v2_isolines_request.py) \| [V2IsolinesRequestDict](amazon_location_service/models/v2_isolines_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CalculateIsolinesResponse](amazon_location_service/models/calculate_isolines_response.py), [CalculateIsolinesErrorBody](amazon_location_service/errors/calculate_isolines_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CalculateIsolinesResponse](amazon_location_service/models/calculate_isolines_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CalculateIsolinesErrorBody](amazon_location_service/errors/calculate_isolines_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoRoutesValidationException](amazon_location_service/models/geo_routes_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def calculate_route(calculator_name: str, *, key: str | None = None, body: RoutesV0CalculatorsCalculateRouteRequest | RoutesV0CalculatorsCalculateRouteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CalculateRouteResponse, CalculateRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to CalculateRoutes or CalculateIsolines unless you require Grab data. CalculateRoute is part of a previous Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 CalculateRoutes operation gives better results for point-to-point routing, while the version 2 CalculateIsolines operation adds support for calculating service areas and travel time envelopes. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Calculates a route given the following required parameters: DeparturePosition and DestinationPosition. Requires that you first create a route calculator resource. By default, a request that doesn't specify a departure time uses the best time of day to travel with the best traffic conditions when calculating the route. Additional options include: Specifyi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.calculate_route("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalculateRouteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateRouteErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.calculate_route("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalculateRouteResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calculator_name</code> | <code>str</code> | The name of the route calculator resource that you want to use to calculate the route. |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[RoutesV0CalculatorsCalculateRouteRequest](amazon_location_service/models/routes_v0_calculators_calculate_route_request.py) \| [RoutesV0CalculatorsCalculateRouteRequestDict](amazon_location_service/models/routes_v0_calculators_calculate_route_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CalculateRouteResponse](amazon_location_service/models/calculate_route_response.py), [CalculateRouteErrorBody](amazon_location_service/errors/calculate_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CalculateRouteResponse](amazon_location_service/models/calculate_route_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CalculateRouteErrorBody](amazon_location_service/errors/calculate_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def calculate_route_matrix(calculator_name: str, *, key: str | None = None, body: RoutesV0CalculatorsCalculateRouteMatrixRequest | RoutesV0CalculatorsCalculateRouteMatrixRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CalculateRouteMatrixResponse, CalculateRouteMatrixErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2 CalculateRouteMatrix unless you require Grab data. This version of CalculateRouteMatrix is part of a previous Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 CalculateRouteMatrix operation gives better results for matrix routing calculations. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Calculates a route matrix given the following required parameters: DeparturePositions and DestinationPositions. CalculateRouteMatrix calculates routes and returns the travel time and travel distance from each departure position to each destination position in the request. For example, given departure positions A and B, and destination positions X and Y, Calcu

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.calculate_route_matrix("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalculateRouteMatrixResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateRouteMatrixErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.calculate_route_matrix("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalculateRouteMatrixResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateRouteMatrixErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calculator_name</code> | <code>str</code> | The name of the route calculator resource that you want to use to calculate the route matrix. |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[RoutesV0CalculatorsCalculateRouteMatrixRequest](amazon_location_service/models/routes_v0_calculators_calculate_route_matrix_request.py) \| [RoutesV0CalculatorsCalculateRouteMatrixRequestDict](amazon_location_service/models/routes_v0_calculators_calculate_route_matrix_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CalculateRouteMatrixResponse](amazon_location_service/models/calculate_route_matrix_response.py), [CalculateRouteMatrixErrorBody](amazon_location_service/errors/calculate_route_matrix_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CalculateRouteMatrixResponse](amazon_location_service/models/calculate_route_matrix_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CalculateRouteMatrixErrorBody](amazon_location_service/errors/calculate_route_matrix_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def calculate_route_matrix_amazon_location_service_operations_api(*, key: str | None = None, body: V2RouteMatrixRequest | V2RouteMatrixRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GeoRoutesCalculateRouteMatrixResponse, CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use CalculateRouteMatrix to compute results for all pairs of Origins to Destinations. Each row corresponds to one entry in Origins. Each entry in the row corresponds to the route from that entry in Origins to an entry in Destinations positions. For more information, see Calculate route matrix in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.calculate_route_matrix_amazon_location_service_operations_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GeoRoutesCalculateRouteMatrixResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.calculate_route_matrix_amazon_location_service_operations_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GeoRoutesCalculateRouteMatrixResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2RouteMatrixRequest](amazon_location_service/models/v2_route_matrix_request.py) \| [V2RouteMatrixRequestDict](amazon_location_service/models/v2_route_matrix_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GeoRoutesCalculateRouteMatrixResponse](amazon_location_service/models/geo_routes_calculate_route_matrix_response.py), [CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody](amazon_location_service/errors/calculate_route_matrix_amazon_location_service_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GeoRoutesCalculateRouteMatrixResponse](amazon_location_service/models/geo_routes_calculate_route_matrix_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody](amazon_location_service/errors/calculate_route_matrix_amazon_location_service_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoRoutesValidationException](amazon_location_service/models/geo_routes_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_tracker_consumer(tracker_name: str, consumer_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateTrackerConsumerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association between a tracker resource and a geofence collection. Once you unlink a tracker resource from a geofence collection, the tracker positions will no longer be automatically evaluated against geofences.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_tracker_consumer("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateTrackerConsumerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_tracker_consumer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateTrackerConsumerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource to be dissociated from the consumer. |
| <code>consumer_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) for the geofence collection to be disassociated from the tracker resource. Used when you need to specify a resource across all Amazon Web Services. Format example: arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollectionConsumer |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateTrackerConsumerErrorBody](amazon_location_service/errors/disassociate_tracker_consumer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateTrackerConsumerErrorBody](amazon_location_service/errors/disassociate_tracker_consumer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def forecast_geofence_events(collection_name: str, *, body: GeofencingV0CollectionsForecastGeofenceEventsRequest | GeofencingV0CollectionsForecastGeofenceEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ForecastGeofenceEventsResponse, ForecastGeofenceEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action forecasts future geofence events that are likely to occur within a specified time horizon if a device continues moving at its current speed. Each forecasted event is associated with a geofence from a provided geofence collection. A forecast event can have one of the following states: ENTER: The device position is outside the referenced geofence, but the device may cross into the geofence during the forecasting time horizon if it maintains its current speed. EXIT: The device position is inside the referenced geofence, but the device may leave the geofence during the forecasted time horizon if the device maintains it's current speed. IDLE:The device is inside the geofence, and it will remain inside the geofence through the end of the time horizon if the device maintains it's current speed. Heading direction is not considered in the current version. The API takes a conservative approach and includes events that can occur for any heading.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.forecast_geofence_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ForecastGeofenceEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForecastGeofenceEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.forecast_geofence_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ForecastGeofenceEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForecastGeofenceEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The name of the geofence collection. |
| <code>body</code> | <code>[GeofencingV0CollectionsForecastGeofenceEventsRequest](amazon_location_service/models/geofencing_v0_collections_forecast_geofence_events_request.py) \| [GeofencingV0CollectionsForecastGeofenceEventsRequestDict](amazon_location_service/models/geofencing_v0_collections_forecast_geofence_events_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ForecastGeofenceEventsResponse](amazon_location_service/models/forecast_geofence_events_response.py), [ForecastGeofenceEventsErrorBody](amazon_location_service/errors/forecast_geofence_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ForecastGeofenceEventsResponse](amazon_location_service/models/forecast_geofence_events_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ForecastGeofenceEventsErrorBody](amazon_location_service/errors/forecast_geofence_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def geocode(*, key: str | None = None, body: V2GeocodeRequest | V2GeocodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GeocodeResponse, GeocodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Geocode converts a textual address or place into geographic coordinates. You can obtain geographic coordinates, address component, and other related information. It supports flexible queries, including free-form text or structured queries with components like street names, postal codes, and regions. The Geocode API can also provide additional features such as time zone information and the inclusion of political views. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more information, see Geocode in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.geocode()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GeocodeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GeocodeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.geocode()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GeocodeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GeocodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2GeocodeRequest](amazon_location_service/models/v2_geocode_request.py) \| [V2GeocodeRequestDict](amazon_location_service/models/v2_geocode_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GeocodeResponse](amazon_location_service/models/geocode_response.py), [GeocodeErrorBody](amazon_location_service/errors/geocode_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GeocodeResponse](amazon_location_service/models/geocode_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GeocodeErrorBody](amazon_location_service/errors/geocode_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoPlacesValidationException](amazon_location_service/models/geo_places_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device_position_history(tracker_name: str, device_id: str, *, body: TrackingV0TrackersDevicesListPositionsRequest | TrackingV0TrackersDevicesListPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDevicePositionHistoryResponse, GetDevicePositionHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the device position history from a tracker resource within a specified range of time. Device positions are deleted after 30 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_device_position_history("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevicePositionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicePositionHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_device_position_history(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevicePositionHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicePositionHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The tracker resource receiving the request for the device position history. |
| <code>device_id</code> | <code>str</code> | The device whose position history you want to retrieve. |
| <code>body</code> | <code>[TrackingV0TrackersDevicesListPositionsRequest](amazon_location_service/models/tracking_v0_trackers_devices_list_positions_request.py) \| [TrackingV0TrackersDevicesListPositionsRequestDict](amazon_location_service/models/tracking_v0_trackers_devices_list_positions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetDevicePositionHistoryResponse](amazon_location_service/models/get_device_position_history_response.py), [GetDevicePositionHistoryErrorBody](amazon_location_service/errors/get_device_position_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDevicePositionHistoryResponse](amazon_location_service/models/get_device_position_history_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDevicePositionHistoryErrorBody](amazon_location_service/errors/get_device_position_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_geofence(collection_name: str, geofence_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGeofenceResponse, GetGeofenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the geofence details from a geofence collection. The returned geometry will always match the geometry format used when the geofence was created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_geofence("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGeofenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGeofenceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_geofence("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGeofenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGeofenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The geofence collection storing the target geofence. |
| <code>geofence_id</code> | <code>str</code> | The geofence you're retrieving details for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetGeofenceResponse](amazon_location_service/models/get_geofence_response.py), [GetGeofenceErrorBody](amazon_location_service/errors/get_geofence_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGeofenceResponse](amazon_location_service/models/get_geofence_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGeofenceErrorBody](amazon_location_service/errors/get_geofence_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_glyphs(font_stack: str, font_unicode_range: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGlyphsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

GetGlyphs returns the map's glyphs. For more information, see Style labels with glyphs in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_glyphs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGlyphsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_glyphs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGlyphsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>font_stack</code> | <code>str</code> | Name of the FontStack to retrieve. Example: Amazon Ember Bold,Noto Sans Bold. The supported font stacks are as follows: Amazon Ember Bold Amazon Ember Bold Italic Amazon Ember Bold,Noto Sans Bold Amazon Ember Bold,Noto Sans Bold,Noto Sans Arabic Bold Amazon Ember Condensed RC BdItalic Amazon Ember Condensed RC Bold Amazon Ember Condensed RC Bold Italic Amazon Ember Condensed RC Bold,Noto Sans Bold Amazon Ember Condensed RC Bold,Noto Sans Bold,Noto Sans Arabic Condensed Bold Amazon Ember Condensed RC Light Amazon Ember Condensed RC Light Italic Amazon Ember Condensed RC LtItalic Amazon Ember Co |
| <code>font_unicode_range</code> | <code>str</code> | A Unicode range of characters to download glyphs for. This must be aligned to multiples of 256. Example: 0-255.pbf |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetGlyphsResponse](amazon_location_service/models/get_glyphs_response.py), [RawError](amazon_location_service/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGlyphsResponse](amazon_location_service/models/get_glyphs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_location_service/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_map_glyphs(map_name: str, font_stack: str, font_unicode_range: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMapGlyphsResponse, GetMapGlyphsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetGlyphs unless you require Grab data. GetMapGlyphs is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetGlyphs operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves glyphs used to display labels on a map.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_map_glyphs(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMapGlyphsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMapGlyphsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_map_glyphs(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMapGlyphsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMapGlyphsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>map_name</code> | <code>str</code> | The map resource associated with the glyph ﬁle. |
| <code>font_stack</code> | <code>str</code> | A comma-separated list of fonts to load glyphs from in order of preference. For example, Noto Sans Regular, Arial Unicode. Valid font stacks for Esri styles: VectorEsriDarkGrayCanvas – Ubuntu Medium Italic \| Ubuntu Medium \| Ubuntu Italic \| Ubuntu Regular \| Ubuntu Bold VectorEsriLightGrayCanvas – Ubuntu Italic \| Ubuntu Regular \| Ubuntu Light \| Ubuntu Bold VectorEsriTopographic – Noto Sans Italic \| Noto Sans Regular \| Noto Sans Bold \| Noto Serif Regular \| Roboto Condensed Light Italic VectorEsriStreets – Arial Regular \| Arial Italic \| Arial Bold VectorEsriNavigation – Arial Regular \| Arial Itali |
| <code>font_unicode_range</code> | <code>str</code> | A Unicode range of characters to download glyphs for. Each response will contain 256 characters. For example, 0–255 includes all characters from range U+0000 to 00FF. Must be aligned to multiples of 256. |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetMapGlyphsResponse](amazon_location_service/models/get_map_glyphs_response.py), [GetMapGlyphsErrorBody](amazon_location_service/errors/get_map_glyphs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMapGlyphsResponse](amazon_location_service/models/get_map_glyphs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMapGlyphsErrorBody](amazon_location_service/errors/get_map_glyphs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_map_sprites(map_name: str, file_name: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMapSpritesResponse, GetMapSpritesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetSprites unless you require Grab data. GetMapSprites is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetSprites operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves the sprite sheet corresponding to a map resource. The sprite sheet is a PNG image paired with a JSON document describing the offsets of individual icons that will be displayed on a rendered map.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_map_sprites("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMapSpritesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMapSpritesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_map_sprites("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMapSpritesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMapSpritesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>map_name</code> | <code>str</code> | The map resource associated with the sprite ﬁle. |
| <code>file_name</code> | <code>str</code> | The name of the sprite ﬁle. Use the following ﬁle names for the sprite sheet: sprites.png sprites@2x.png for high pixel density displays For the JSON document containing image offsets. Use the following ﬁle names: sprites.json sprites@2x.json for high pixel density displays |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetMapSpritesResponse](amazon_location_service/models/get_map_sprites_response.py), [GetMapSpritesErrorBody](amazon_location_service/errors/get_map_sprites_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMapSpritesResponse](amazon_location_service/models/get_map_sprites_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMapSpritesErrorBody](amazon_location_service/errors/get_map_sprites_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_map_style_descriptor(map_name: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMapStyleDescriptorResponse, GetMapStyleDescriptorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetStyleDescriptor unless you require Grab data. GetMapStyleDescriptor is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetStyleDescriptor operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves the map style descriptor from a map resource. The style descriptor contains speciﬁcations on how features render on a map. For example, what data to display, what order to display the data in, and the style for the data. Style descriptors follow the Mapbox Style Specification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_map_style_descriptor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMapStyleDescriptorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMapStyleDescriptorErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_map_style_descriptor("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMapStyleDescriptorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMapStyleDescriptorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>map_name</code> | <code>str</code> | The map resource to retrieve the style descriptor from. |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetMapStyleDescriptorResponse](amazon_location_service/models/get_map_style_descriptor_response.py), [GetMapStyleDescriptorErrorBody](amazon_location_service/errors/get_map_style_descriptor_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMapStyleDescriptorResponse](amazon_location_service/models/get_map_style_descriptor_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMapStyleDescriptorErrorBody](amazon_location_service/errors/get_map_style_descriptor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_map_tile(map_name: str, z: str, x: str, y: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMapTileResponse, GetMapTileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetTile unless you require Grab data. GetMapTile is part of a previous Amazon Location Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetTile operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves a vector data tile from the map resource. Map tiles are used by clients to render a map. they're addressed using a grid arrangement with an X coordinate, Y coordinate, and Z (zoom) level. The origin (0, 0) is the top left of the map. Increasing the zoom level by 1 doubles both the X and Y dimensions, so a tile containing data for the entire world at (0/0/0) will be split into 4 tiles at zoom 1 (1/0/0, 1/0/1, 1/1/0, 1/1

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_map_tile(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMapTileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMapTileErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_map_tile(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMapTileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMapTileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>map_name</code> | <code>str</code> | The map resource to retrieve the map tiles from. |
| <code>z</code> | <code>str</code> | The zoom value for the map tile. |
| <code>x</code> | <code>str</code> | The X axis value for the map tile. |
| <code>y</code> | <code>str</code> | The Y axis value for the map tile. |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetMapTileResponse](amazon_location_service/models/get_map_tile_response.py), [GetMapTileErrorBody](amazon_location_service/errors/get_map_tile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMapTileResponse](amazon_location_service/models/get_map_tile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMapTileErrorBody](amazon_location_service/errors/get_map_tile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sprites(file_name: str, style: StyleOrStr, color_scheme: ColorSchemeOrStr, variant: VariantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSpritesResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

GetSprites returns the map's sprites. For more information, see Style iconography with sprites in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_sprites(
    "some example string", Style.STANDARD, ColorScheme.LIGHT, Variant.DEFAULT
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSpritesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_sprites(
    "some example string", Style.STANDARD, ColorScheme.LIGHT, Variant.DEFAULT
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSpritesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_name</code> | <code>str</code> | Sprites API: The name of the sprite ﬁle to retrieve, following pattern sprites(@2x)?\.(png\|json). Example: sprites.png |
| <code>style</code> | <code>[StyleOrStr](amazon_location_service/models/enums/style.py)</code> | Style specifies the desired map style for the Sprites APIs. |
| <code>color_scheme</code> | <code>[ColorSchemeOrStr](amazon_location_service/models/enums/color_scheme.py)</code> | Sets the color tone for the map sprites, such as dark and light. Example: Light Default value: Light Valid values for ColorScheme are case sensitive. |
| <code>variant</code> | <code>[VariantOrStr](amazon_location_service/models/enums/variant.py)</code> | Optimizes map styles for specific use case or industry. You can choose allowed variant only with Standard map style. Example: Default Valid values for Variant are case sensitive. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetSpritesResponse](amazon_location_service/models/get_sprites_response.py), [RawError](amazon_location_service/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSpritesResponse](amazon_location_service/models/get_sprites_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_location_service/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_static_map(file_name: str, height: int, width: int, *, bounding_box: str | None = None, bounded_positions: str | None = None, center: str | None = None, color_scheme: ColorSchemeVariantNzclcaOrStr | None = None, compact_overlay: str | None = None, crop_labels: bool | None = None, geojson_overlay: str | None = None, key: str | None = None, label_size: LabelSizeOrStr | None = None, lang: str | None = None, padding: int | None = None, political_view: str | None = None, pois: PoisOrStr | None = None, radius: int | None = None, scale_unit: ScaleUnitOrStr | None = None, style: StyleGetStaticMapOrStr | None = None, zoom: float | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStaticMapResponse, GetStaticMapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

GetStaticMap provides high-quality static map images with customizable options. You can modify the map's appearance and overlay additional information. It's an ideal solution for applications requiring tailored static map snapshots. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more information, see the following topics in the Amazon Location Service Developer Guide: Static maps Customize static maps Overlay on the static map

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_static_map("some example string", 1, 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStaticMapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStaticMapErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_static_map("some example string", 1, 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStaticMapResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStaticMapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_name</code> | <code>str</code> | The map scaling parameter to size the image, icons, and labels. It follows the pattern of ^map(@2x)?$. Example: map, map@2x |
| <code>height</code> | <code>int</code> | Specifies the height of the map image. |
| <code>width</code> | <code>int</code> | Specifies the width of the map image. |
| <code>bounding_box</code> | <code>str \| None</code> | Takes in two pairs of coordinates in World Geodetic System (WGS 84) format: [longitude, latitude], denoting south-westerly and north-easterly edges of the image. The underlying area becomes the view of the image. Example: -123.17075,49.26959,-123.08125,49.31429<br>**Default**: <code>None</code> |
| <code>bounded_positions</code> | <code>str \| None</code> | Takes in two or more pair of coordinates in World Geodetic System (WGS 84) format: [longitude, latitude], with each coordinate separated by a comma. The API will generate an image to encompass all of the provided coordinates. Cannot be used with Zoom and or Radius Example: 97.170451,78.039098,99.045536,27.176178<br>**Default**: <code>None</code> |
| <code>center</code> | <code>str \| None</code> | Takes in a pair of coordinates in World Geodetic System (WGS 84) format: [longitude, latitude], which becomes the center point of the image. This parameter requires that either zoom or radius is set. Cannot be used with Zoom and or Radius Example: 49.295,-123.108<br>**Default**: <code>None</code> |
| <code>color_scheme</code> | <code>[ColorSchemeVariantNzclcaOrStr](amazon_location_service/models/enums/color_scheme_variant_nzclca.py) \| None</code> | Sets the color tone for the map, such as dark and light. Example: Light Default value: Light Valid values for ColorScheme are case sensitive.<br>**Default**: <code>None</code> |
| <code>compact_overlay</code> | <code>str \| None</code> | Takes in a string to draw geometries on the image. The input is a comma separated format as follows format: [Lon, Lat] Example: line:-122.407653,37.798557,-122.413291,37.802443;color=%23DD0000;width=7;outline-color=#00DD00;outline-width=5yd\|point:-122.40572,37.80004;label=Fog Hill Market;size=large;text-color=%23DD0000;color=#EE4B2B Currently it supports the following geometry types: point, line and polygon. It does not support multiPoint , multiLine and multiPolgyon.<br>**Default**: <code>None</code> |
| <code>crop_labels</code> | <code>bool \| None</code> | It is a flag that takes in true or false. It prevents the labels that are on the edge of the image from being cut or obscured.<br>**Default**: <code>None</code> |
| <code>geojson_overlay</code> | <code>str \| None</code> | Takes in a string to draw geometries on the image. The input is a valid GeoJSON collection object. Example: {"type":"FeatureCollection","features": [{"type":"Feature","geometry":{"type":"MultiPoint","coordinates": [[-90.076345,51.504107],[-0.074451,51.506892]]},"properties": {"color":"#00DD00"}}]}<br>**Default**: <code>None</code> |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>label_size</code> | <code>[LabelSizeOrStr](amazon_location_service/models/enums/label_size.py) \| None</code> | Overrides the label size auto-calculated by FileName. Takes in one of the values - Small or Large.<br>**Default**: <code>None</code> |
| <code>lang</code> | <code>str \| None</code> | Specifies the language on the map labels using the BCP 47 language tag, limited to ISO 639-1 two-letter language codes. If the specified language data isn't available for the map image, the labels will default to the regional primary language. Supported codes: ar as az be bg bn bs ca cs cy da de el en es et eu fi fo fr ga gl gn gu he hi hr hu hy id is it ja ka kk km kn ko ky lt lv mk ml mr ms mt my nl no or pa pl pt ro ru sk sl sq sr sv ta te th tr uk uz vi zh<br>**Default**: <code>None</code> |
| <code>padding</code> | <code>int \| None</code> | Applies additional space (in pixels) around overlay feature to prevent them from being cut or obscured. Value for max and min is determined by: Min: 1 Max: min(height, width)/4 Example: 100<br>**Default**: <code>None</code> |
| <code>political_view</code> | <code>str \| None</code> | Specifies the political view, using ISO 3166-2 or ISO 3166-3 country code format. The following political views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice Field and Tierra Del Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands EGY: Egypt's view on Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi Triangle MAR: Morocco's view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the Halaib Triangle SRB: Serbia's view on Kosovo, Vukovar, and Sarengrad Islands SUR: Suriname's view on the Co<br>**Default**: <code>None</code> |
| <code>pois</code> | <code>[PoisOrStr](amazon_location_service/models/enums/pois.py) \| None</code> | Determines if the result image will display icons representing points of interest on the map.<br>**Default**: <code>None</code> |
| <code>radius</code> | <code>int \| None</code> | Used with center parameter, it specifies the zoom of the image where you can control it on a granular level. Takes in any value &gt;= 1. Example: 1500 Cannot be used with Zoom. Unit: Meters<br>**Default**: <code>None</code> |
| <code>scale_unit</code> | <code>[ScaleUnitOrStr](amazon_location_service/models/enums/scale_unit.py) \| None</code> | Displays a scale on the bottom right of the map image with the unit specified in the input. Example: KilometersMiles, Miles, Kilometers, MilesKilometers<br>**Default**: <code>None</code> |
| <code>style</code> | <code>[StyleGetStaticMapOrStr](amazon_location_service/models/enums/style_get_static_map.py) \| None</code> | Style specifies the desired map style.<br>**Default**: <code>None</code> |
| <code>zoom</code> | <code>float \| None</code> | Specifies the zoom level of the map image. Cannot be used with Radius.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetStaticMapResponse](amazon_location_service/models/get_static_map_response.py), [GetStaticMapErrorBody](amazon_location_service/errors/get_static_map_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStaticMapResponse](amazon_location_service/models/get_static_map_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStaticMapErrorBody](amazon_location_service/errors/get_static_map_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoMapsValidationException](amazon_location_service/models/geo_maps_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_style_descriptor(style: StyleOrStr, *, color_scheme: ColorSchemeVariantNzclcaOrStr | None = None, political_view: str | None = None, terrain: TerrainOrStr | None = None, contour_density: ContourDensityOrStr | None = None, traffic: TrafficOrStr | None = None, travel_modes: list[TravelModeOrStr] | None = None, buildings: BuildingsOrStr | None = None, poi_density: PoiDensityOrStr | None = None, poi_categories: list[PoiCategoryOrStr] | None = None, key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStyleDescriptorResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

GetStyleDescriptor returns information about the style. For more information, see Style dynamic maps in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_style_descriptor(Style.STANDARD)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStyleDescriptorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_style_descriptor(Style.STANDARD)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStyleDescriptorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>style</code> | <code>[StyleOrStr](amazon_location_service/models/enums/style.py)</code> | Style specifies the desired map style. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the Standard and Monochrome values. |
| <code>color_scheme</code> | <code>[ColorSchemeVariantNzclcaOrStr](amazon_location_service/models/enums/color_scheme_variant_nzclca.py) \| None</code> | Sets the color tone for the map, such as dark and light. Example: Light Default value: Light Valid values for ColorScheme are case sensitive.<br>**Default**: <code>None</code> |
| <code>political_view</code> | <code>str \| None</code> | Specifies the political view using ISO 3166-2 or ISO 3166-3 country code format. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. The following political views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice Field and Tierra Del Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands EGY: Egypt's view on Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi Triangle MAR: Morocco's view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the Halaib Triangle SRB: Serb<br>**Default**: <code>None</code> |
| <code>terrain</code> | <code>[TerrainOrStr](amazon_location_service/models/enums/terrain.py) \| None</code> | Adjusts how physical terrain details are rendered on the map. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. The following terrain styles are currently supported: Hillshade: Displays the physical terrain details through shading and highlighting of elevation change and geographic features. Terrain3D: Displays physical terrain details and elevations as a three-dimensional model. Hillshade is valid only for the Standard and Monochrome map styles.<br>**Default**: <code>None</code> |
| <code>contour_density</code> | <code>[ContourDensityOrStr](amazon_location_service/models/enums/contour_density.py) \| None</code> | Displays the shape and steepness of terrain features using elevation lines. The density value controls how densely the available contour line information is rendered on the map. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid for all map styles except Satellite.<br>**Default**: <code>None</code> |
| <code>traffic</code> | <code>[TrafficOrStr](amazon_location_service/models/enums/traffic.py) \| None</code> | Displays real-time traffic information overlay on map, such as incident events and flow events. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid for all map styles except Satellite.<br>**Default**: <code>None</code> |
| <code>travel_modes</code> | <code>list&#91;[TravelModeOrStr](amazon_location_service/models/enums/travel_mode.py)&#93; \| None</code> | Renders additional map information relevant to selected travel modes. Information for multiple travel modes can be displayed simultaneously, although this increases the overall information density rendered on the map. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid for all map styles except Satellite.<br>**Default**: <code>None</code> |
| <code>buildings</code> | <code>[BuildingsOrStr](amazon_location_service/models/enums/buildings.py) \| None</code> | Adjusts how building details are rendered on the map. The following building styles are currently supported: Buildings3D: Displays buildings as three-dimensional extrusions on the map. Buildings3D is valid only for the Standard and Monochrome map styles.<br>**Default**: <code>None</code> |
| <code>poi_density</code> | <code>[PoiDensityOrStr](amazon_location_service/models/enums/poi_density.py) \| None</code> | Controls how densely points of interest are rendered on the map. The density value controls the zoom level at which each category of points of interest appears, and how quickly less prominent points of interest are revealed as you zoom in. Denser values display more points of interest at lower zoom levels. Use Off to hide all points of interest. When you omit this parameter, the map renders at Default density. The difference between density values is most noticeable at mid-range zoom levels. At high zoom levels, all density values converge on displaying every available point of interest. This<br>**Default**: <code>None</code> |
| <code>poi_categories</code> | <code>list&#91;[PoiCategoryOrStr](amazon_location_service/models/enums/poi_category.py)&#93; \| None</code> | Renders only the specified categories of points of interest. When you omit this parameter, the map renders all categories. The following categories are currently supported: FoodAndDrink Entertainment SightsAndMuseums Transportation Accommodations LeisureAndOutdoor Shopping BusinessAndServices FacilitiesAndBuildings Specify each category as a separate poi-categories query parameter. Duplicate values are rejected. This parameter has no effect when poi-density is set to Off, which hides all points of interest regardless of category. This parameter is valid only for the Standard and Hybrid map sty<br>**Default**: <code>None</code> |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetStyleDescriptorResponse](amazon_location_service/models/get_style_descriptor_response.py), [RawError](amazon_location_service/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStyleDescriptorResponse](amazon_location_service/models/get_style_descriptor_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_location_service/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_tile(tileset: str, z: str, x: str, y: str, *, additional_features: list[AdditionalFeatureOrStr] | None = None, key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTileResponse, GetTileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

GetTile returns a tile. Map tiles are used by clients to render a map. They're addressed using a grid arrangement with an X coordinate, Y coordinate, and Z (zoom) level. For more information, see Tiles in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_tile(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTileErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_tile(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tileset</code> | <code>str</code> | Specifies the desired tile set. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the vector.basemap value. Valid Values: raster.satellite \| vector.basemap \| vector.traffic \| raster.dem |
| <code>z</code> | <code>str</code> | The zoom value for the map tile. |
| <code>x</code> | <code>str</code> | The X axis value for the map tile. |
| <code>y</code> | <code>str</code> | The Y axis value for the map tile. |
| <code>additional_features</code> | <code>list&#91;[AdditionalFeatureOrStr](amazon_location_service/models/enums/additional_feature.py)&#93; \| None</code> | A list of optional additional parameters such as map styles that can be requested for each result. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.<br>**Default**: <code>None</code> |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetTileResponse](amazon_location_service/models/get_tile_response.py), [GetTileErrorBody](amazon_location_service/errors/get_tile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTileResponse](amazon_location_service/models/get_tile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTileErrorBody](amazon_location_service/errors/get_tile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoMapsValidationException](amazon_location_service/models/geo_maps_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_device_positions(tracker_name: str, *, body: TrackingV0TrackersListPositionsRequest | TrackingV0TrackersListPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDevicePositionsResponse, ListDevicePositionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A batch request to retrieve all device positions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_device_positions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevicePositionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevicePositionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_device_positions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevicePositionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevicePositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The tracker resource containing the requested devices. |
| <code>body</code> | <code>[TrackingV0TrackersListPositionsRequest](amazon_location_service/models/tracking_v0_trackers_list_positions_request.py) \| [TrackingV0TrackersListPositionsRequestDict](amazon_location_service/models/tracking_v0_trackers_list_positions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListDevicePositionsResponse](amazon_location_service/models/list_device_positions_response.py), [ListDevicePositionsErrorBody](amazon_location_service/errors/list_device_positions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDevicePositionsResponse](amazon_location_service/models/list_device_positions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDevicePositionsErrorBody](amazon_location_service/errors/list_device_positions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_geofences(collection_name: str, *, body: GeofencingV0CollectionsListGeofencesRequest | GeofencingV0CollectionsListGeofencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGeofencesResponse, ListGeofencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists geofences stored in a given geofence collection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_geofences("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGeofencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGeofencesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_geofences("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGeofencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGeofencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The name of the geofence collection storing the list of geofences. |
| <code>body</code> | <code>[GeofencingV0CollectionsListGeofencesRequest](amazon_location_service/models/geofencing_v0_collections_list_geofences_request.py) \| [GeofencingV0CollectionsListGeofencesRequestDict](amazon_location_service/models/geofencing_v0_collections_list_geofences_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListGeofencesResponse](amazon_location_service/models/list_geofences_response.py), [ListGeofencesErrorBody](amazon_location_service/errors/list_geofences_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGeofencesResponse](amazon_location_service/models/list_geofences_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGeofencesErrorBody](amazon_location_service/errors/list_geofences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tracker_consumers(tracker_name: str, *, body: TrackingV0TrackersListConsumersRequest | TrackingV0TrackersListConsumersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTrackerConsumersResponse, ListTrackerConsumersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists geofence collections currently associated to the given tracker resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tracker_consumers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrackerConsumersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrackerConsumersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tracker_consumers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrackerConsumersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrackerConsumersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The tracker resource whose associated geofence collections you want to list. |
| <code>body</code> | <code>[TrackingV0TrackersListConsumersRequest](amazon_location_service/models/tracking_v0_trackers_list_consumers_request.py) \| [TrackingV0TrackersListConsumersRequestDict](amazon_location_service/models/tracking_v0_trackers_list_consumers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListTrackerConsumersResponse](amazon_location_service/models/list_tracker_consumers_response.py), [ListTrackerConsumersErrorBody](amazon_location_service/errors/list_tracker_consumers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTrackerConsumersResponse](amazon_location_service/models/list_tracker_consumers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTrackerConsumersErrorBody](amazon_location_service/errors/list_tracker_consumers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def optimize_waypoints(*, key: str | None = None, body: V2OptimizeWaypointsRequest | V2OptimizeWaypointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[OptimizeWaypointsResponse, OptimizeWaypointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

OptimizeWaypoints calculates the optimal order to travel between a set of waypoints to minimize either the travel time or the distance travelled during the journey, based on road network restrictions and the traffic pattern data. For more information, see Optimize waypoints in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.optimize_waypoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OptimizeWaypointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OptimizeWaypointsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.optimize_waypoints()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type OptimizeWaypointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OptimizeWaypointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2OptimizeWaypointsRequest](amazon_location_service/models/v2_optimize_waypoints_request.py) \| [V2OptimizeWaypointsRequestDict](amazon_location_service/models/v2_optimize_waypoints_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[OptimizeWaypointsResponse](amazon_location_service/models/optimize_waypoints_response.py), [OptimizeWaypointsErrorBody](amazon_location_service/errors/optimize_waypoints_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[OptimizeWaypointsResponse](amazon_location_service/models/optimize_waypoints_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[OptimizeWaypointsErrorBody](amazon_location_service/errors/optimize_waypoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoRoutesValidationException](amazon_location_service/models/geo_routes_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_geofence(collection_name: str, geofence_id: str, *, body: GeofencingV0CollectionsGeofencesRequest | GeofencingV0CollectionsGeofencesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutGeofenceResponse, PutGeofenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stores a geofence geometry in a given geofence collection, or updates the geometry of an existing geofence if a geofence ID is included in the request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_geofence("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutGeofenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutGeofenceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_geofence("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutGeofenceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutGeofenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The geofence collection to store the geofence in. |
| <code>geofence_id</code> | <code>str</code> | An identifier for the geofence. For example, ExampleGeofence-1. |
| <code>body</code> | <code>[GeofencingV0CollectionsGeofencesRequest](amazon_location_service/models/geofencing_v0_collections_geofences_request.py) \| [GeofencingV0CollectionsGeofencesRequestDict](amazon_location_service/models/geofencing_v0_collections_geofences_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[PutGeofenceResponse](amazon_location_service/models/put_geofence_response.py), [PutGeofenceErrorBody](amazon_location_service/errors/put_geofence_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutGeofenceResponse](amazon_location_service/models/put_geofence_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutGeofenceErrorBody](amazon_location_service/errors/put_geofence_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reverse_geocode(*, key: str | None = None, body: V2ReverseGeocodeRequest | V2ReverseGeocodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReverseGeocodeResponse, ReverseGeocodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

ReverseGeocode converts geographic coordinates into a human-readable address or place. You can obtain address component, and other related information such as place type, category, street information. The Reverse Geocode API supports filtering to on place type so that you can refine result based on your need. Also, The Reverse Geocode API can also provide additional features such as time zone information and the inclusion of political views. For more information, see Reverse Geocode in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reverse_geocode()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReverseGeocodeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReverseGeocodeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reverse_geocode()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReverseGeocodeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReverseGeocodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2ReverseGeocodeRequest](amazon_location_service/models/v2_reverse_geocode_request.py) \| [V2ReverseGeocodeRequestDict](amazon_location_service/models/v2_reverse_geocode_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ReverseGeocodeResponse](amazon_location_service/models/reverse_geocode_response.py), [ReverseGeocodeErrorBody](amazon_location_service/errors/reverse_geocode_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReverseGeocodeResponse](amazon_location_service/models/reverse_geocode_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ReverseGeocodeErrorBody](amazon_location_service/errors/reverse_geocode_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoPlacesValidationException](amazon_location_service/models/geo_places_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_nearby(*, key: str | None = None, body: V2SearchNearbyRequest | V2SearchNearbyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchNearbyResponse, SearchNearbyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

SearchNearby queries for points of interest within a radius from a central coordinates, returning place results with optional filters such as categories, business chains, food types and more. The API returns details such as a place name, address, phone, category, food type, contact, opening hours. Also, the API can return phonemes, time zones and more based on requested parameters. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more information, see Search Nearby in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_nearby()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchNearbyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchNearbyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_nearby()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchNearbyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchNearbyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2SearchNearbyRequest](amazon_location_service/models/v2_search_nearby_request.py) \| [V2SearchNearbyRequestDict](amazon_location_service/models/v2_search_nearby_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[SearchNearbyResponse](amazon_location_service/models/search_nearby_response.py), [SearchNearbyErrorBody](amazon_location_service/errors/search_nearby_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchNearbyResponse](amazon_location_service/models/search_nearby_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchNearbyErrorBody](amazon_location_service/errors/search_nearby_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoPlacesValidationException](amazon_location_service/models/geo_places_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_place_index_for_position(index_name: str, *, key: str | None = None, body: PlacesV0IndexesSearchPositionRequest | PlacesV0IndexesSearchPositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchPlaceIndexForPositionResponse, SearchPlaceIndexForPositionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to ReverseGeocode or SearchNearby unless you require Grab data. SearchPlaceIndexForPosition is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 ReverseGeocode operation gives better results in the address reverse-geocoding use case, while the version 2 SearchNearby operation gives better results when searching for businesses and points of interest near a specific location. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Reverse geocodes a given coordinate and returns a legible address. Allows you to search for Places or points of interest near a given position.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_place_index_for_position("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchPlaceIndexForPositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchPlaceIndexForPositionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_place_index_for_position("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchPlaceIndexForPositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchPlaceIndexForPositionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>index_name</code> | <code>str</code> | The name of the place index resource you want to use for the search. |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PlacesV0IndexesSearchPositionRequest](amazon_location_service/models/places_v0_indexes_search_position_request.py) \| [PlacesV0IndexesSearchPositionRequestDict](amazon_location_service/models/places_v0_indexes_search_position_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[SearchPlaceIndexForPositionResponse](amazon_location_service/models/search_place_index_for_position_response.py), [SearchPlaceIndexForPositionErrorBody](amazon_location_service/errors/search_place_index_for_position_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchPlaceIndexForPositionResponse](amazon_location_service/models/search_place_index_for_position_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchPlaceIndexForPositionErrorBody](amazon_location_service/errors/search_place_index_for_position_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_place_index_for_suggestions(index_name: str, *, key: str | None = None, body: PlacesV0IndexesSearchSuggestionsRequest | PlacesV0IndexesSearchSuggestionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchPlaceIndexForSuggestionsResponse, SearchPlaceIndexForSuggestionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Suggest or Autocomplete unless you require Grab data. SearchPlaceIndexForSuggestions is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 Suggest operation gives better results for typeahead place search suggestions with fuzzy matching, while the version 2 Autocomplete operation gives better results for address completion based on partial input. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Generates suggestions for addresses and points of interest based on partial or misspelled free-form text. This operation is also known as autocomplete, autosuggest, or fuzzy matching. Optional parameters let you narrow your search results by bounding box or country, or bias your search toward a specific position on the globe. You can

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_place_index_for_suggestions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchPlaceIndexForSuggestionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchPlaceIndexForSuggestionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_place_index_for_suggestions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchPlaceIndexForSuggestionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchPlaceIndexForSuggestionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>index_name</code> | <code>str</code> | The name of the place index resource you want to use for the search. |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[PlacesV0IndexesSearchSuggestionsRequest](amazon_location_service/models/places_v0_indexes_search_suggestions_request.py) \| [PlacesV0IndexesSearchSuggestionsRequestDict](amazon_location_service/models/places_v0_indexes_search_suggestions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[SearchPlaceIndexForSuggestionsResponse](amazon_location_service/models/search_place_index_for_suggestions_response.py), [SearchPlaceIndexForSuggestionsErrorBody](amazon_location_service/errors/search_place_index_for_suggestions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchPlaceIndexForSuggestionsResponse](amazon_location_service/models/search_place_index_for_suggestions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchPlaceIndexForSuggestionsErrorBody](amazon_location_service/errors/search_place_index_for_suggestions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_text(*, key: str | None = None, body: V2SearchTextRequest | V2SearchTextRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchTextResponse, SearchTextErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

SearchText searches for geocode and place information. You can then complete a follow-up query suggested from the Suggest API via a query id. For more information, see Search Text in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_text()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchTextResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchTextErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_text()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchTextResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchTextErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2SearchTextRequest](amazon_location_service/models/v2_search_text_request.py) \| [V2SearchTextRequestDict](amazon_location_service/models/v2_search_text_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[SearchTextResponse](amazon_location_service/models/search_text_response.py), [SearchTextErrorBody](amazon_location_service/errors/search_text_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchTextResponse](amazon_location_service/models/search_text_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchTextErrorBody](amazon_location_service/errors/search_text_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoPlacesValidationException](amazon_location_service/models/geo_places_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def snap_to_roads(*, key: str | None = None, body: V2SnapToRoadsRequest | V2SnapToRoadsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SnapToRoadsResponse, SnapToRoadsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

SnapToRoads matches GPS trace to roads most likely traveled on. For more information, see Snap to Roads in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.snap_to_roads()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SnapToRoadsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SnapToRoadsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.snap_to_roads()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SnapToRoadsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SnapToRoadsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2SnapToRoadsRequest](amazon_location_service/models/v2_snap_to_roads_request.py) \| [V2SnapToRoadsRequestDict](amazon_location_service/models/v2_snap_to_roads_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[SnapToRoadsResponse](amazon_location_service/models/snap_to_roads_response.py), [SnapToRoadsErrorBody](amazon_location_service/errors/snap_to_roads_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SnapToRoadsResponse](amazon_location_service/models/snap_to_roads_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SnapToRoadsErrorBody](amazon_location_service/errors/snap_to_roads_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoRoutesValidationException](amazon_location_service/models/geo_routes_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suggest(*, key: str | None = None, body: V2SuggestRequest | V2SuggestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuggestResponse, SuggestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Suggest provides intelligent predictions or recommendations based on the user's input or context, such as relevant places, points of interest, query terms or search category. It is designed to help users find places or point of interests candidates or identify a follow on query based on incomplete or misspelled queries. It returns a list of possible matches or refinements that can be used to formulate a more accurate query. Users can select the most appropriate suggestion and use it for further searching. The API provides options for filtering results by location and other attributes, and allows for additional features like phonemes and timezones. The response includes refined query terms and detailed place information. For more information, see Suggest in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.suggest()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuggestResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuggestErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.suggest()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuggestResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuggestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2SuggestRequest](amazon_location_service/models/v2_suggest_request.py) \| [V2SuggestRequestDict](amazon_location_service/models/v2_suggest_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[SuggestResponse](amazon_location_service/models/suggest_response.py), [SuggestErrorBody](amazon_location_service/errors/suggest_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuggestResponse](amazon_location_service/models/suggest_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SuggestErrorBody](amazon_location_service/errors/suggest_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoPlacesValidationException](amazon_location_service/models/geo_places_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Places

> Source: [Places](amazon_location_service/apis/places.py)

<details>
<summary><code>def create_place_index(*, body: PlacesV0IndexesRequest | PlacesV0IndexesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePlaceIndexResponse, CreatePlaceIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Places API V2 unless you require Grab data. CreatePlaceIndex is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Places API version 2 has a simplified interface that can be used without creating or managing place index resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Places V2 API Reference or the Developer Guide. Creates a place index resource in your Amazon Web Services account. Use a place index resource to geocode addresses and other text queries by using the SearchPlaceIndexForText operation, and reverse geocode coordinates by using the SearchPlaceIndexForPosition operation, and enable autosuggestions by using the SearchPlaceIndexForSuggestions operation. If your applicat

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.places.with_raw_response.create_place_index()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePlaceIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePlaceIndexErrorBody
```

**Async**

```python
result = await async_client.places.with_raw_response.create_place_index()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePlaceIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePlaceIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PlacesV0IndexesRequest](amazon_location_service/models/places_v0_indexes_request.py) \| [PlacesV0IndexesRequestDict](amazon_location_service/models/places_v0_indexes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CreatePlaceIndexResponse](amazon_location_service/models/create_place_index_response.py), [CreatePlaceIndexErrorBody](amazon_location_service/errors/create_place_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePlaceIndexResponse](amazon_location_service/models/create_place_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePlaceIndexErrorBody](amazon_location_service/errors/create_place_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_location_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_place_index(index_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeletePlaceIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Places API V2 unless you require Grab data. DeletePlaceIndex is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Places API version 2 has a simplified interface that can be used without creating or managing place index resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Places V2 API Reference or the Developer Guide. Deletes a place index resource from your Amazon Web Services account. This operation deletes the resource permanently.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.places.with_raw_response.delete_place_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePlaceIndexErrorBody
```

**Async**

```python
result = await async_client.places.with_raw_response.delete_place_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePlaceIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>index_name</code> | <code>str</code> | The name of the place index resource to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeletePlaceIndexErrorBody](amazon_location_service/errors/delete_place_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeletePlaceIndexErrorBody](amazon_location_service/errors/delete_place_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_place_index(index_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePlaceIndexResponse, DescribePlaceIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Places API V2 unless you require Grab data. DescribePlaceIndex is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Places API version 2 has a simplified interface that can be used without creating or managing place index resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Places V2 API Reference or the Developer Guide. Retrieves the place index resource details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.places.with_raw_response.describe_place_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePlaceIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePlaceIndexErrorBody
```

**Async**

```python
result = await async_client.places.with_raw_response.describe_place_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePlaceIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePlaceIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>index_name</code> | <code>str</code> | The name of the place index resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[DescribePlaceIndexResponse](amazon_location_service/models/describe_place_index_response.py), [DescribePlaceIndexErrorBody](amazon_location_service/errors/describe_place_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePlaceIndexResponse](amazon_location_service/models/describe_place_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePlaceIndexErrorBody](amazon_location_service/errors/describe_place_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_place(index_name: str, place_id: str, *, language: str | None = None, key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPlaceResponse, GetPlaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2 GetPlace operation unless you require Grab data. This version of GetPlace is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). Version 2 of the GetPlace operation interoperates with the rest of the Places V2 API, while this version does not. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Places V2 API Reference or the Developer Guide. Finds a place by its unique ID. A PlaceId is returned by other search operations. A PlaceId is valid only if all of the following are the same in the original search request and the call to GetPlace. Customer Amazon Web Services account Amazon Web Services Region Data provider specified in the place index resource If your Place index resource is configured

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.places.with_raw_response.get_place("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPlaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlaceErrorBody
```

**Async**

```python
result = await async_client.places.with_raw_response.get_place("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPlaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>index_name</code> | <code>str</code> | The name of the place index resource that you want to use for the search. |
| <code>place_id</code> | <code>str</code> | The identifier of the place to find. |
| <code>language</code> | <code>str \| None</code> | The preferred language used to return results. The value must be a valid BCP 47 language tag, for example, en for English. This setting affects the languages used in the results, but not the results themselves. If no language is specified, or not supported for a particular result, the partner automatically chooses a language for the result. For an example, we'll use the Greek language. You search for a location around Athens, Greece, with the language parameter set to en. The city in the results will most likely be returned as Athens. If you set the language parameter to el, for Greek, then th<br>**Default**: <code>None</code> |
| <code>key</code> | <code>str \| None</code> | The optional API key to authorize the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetPlaceResponse](amazon_location_service/models/get_place_response.py), [GetPlaceErrorBody](amazon_location_service/errors/get_place_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPlaceResponse](amazon_location_service/models/get_place_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPlaceErrorBody](amazon_location_service/errors/get_place_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_place_amazon_location_service_places_api(place_id: str, *, additional_features: list[AdditionalFeatureAmazonLocationServicePlacesApiOrStr] | None = None, language: str | None = None, political_view: str | None = None, intended_use: IntendedUseAmazonLocationServicePlacesApiOrStr | None = None, key: str | None = None, address_names_mode: AddressNamesModeAmazonLocationServicePlacesApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GeoPlacesGetPlaceResponse, GetPlaceAmazonLocationServicePlacesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

GetPlace finds a place by its unique ID. A PlaceId is returned by other place operations. For more information, see GetPlace in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.places.with_raw_response.get_place_amazon_location_service_places_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GeoPlacesGetPlaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlaceAmazonLocationServicePlacesApiErrorBody
```

**Async**

```python
result = await async_client.places.with_raw_response.get_place_amazon_location_service_places_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GeoPlacesGetPlaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlaceAmazonLocationServicePlacesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>place_id</code> | <code>str</code> | The PlaceId of the place you wish to receive the information for. |
| <code>additional_features</code> | <code>list&#91;[AdditionalFeatureAmazonLocationServicePlacesApiOrStr](amazon_location_service/models/enums/additional_feature_amazon_location_service_places_api.py)&#93; \| None</code> | A list of optional additional parameters such as time zone that can be requested for each result. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the TimeZone value.<br>**Default**: <code>None</code> |
| <code>language</code> | <code>str \| None</code> | A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data for the result in the requested language, data will be returned in the default language for the entry. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the following codes: en, id, km, lo, ms, my, pt, th, tl, vi, zh<br>**Default**: <code>None</code> |
| <code>political_view</code> | <code>str \| None</code> | The alpha-2 or alpha-3 character code for the political view of a country. The political view applies to the results of the request to represent unresolved territorial claims through the point of view of the specified country. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.<br>**Default**: <code>None</code> |
| <code>intended_use</code> | <code>[IntendedUseAmazonLocationServicePlacesApiOrStr](amazon_location_service/models/enums/intended_use_amazon_location_service_places_api.py) \| None</code> | Indicates if the query results will be persisted in customer infrastructure. Defaults to SingleUse (not stored). Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. When storing GetPlace responses, you must set this field to Storage to comply with the terms of service. These requests will be charged at a higher rate. Please review the user agreement and service pricing structure to determine the correct setting for your use case.<br>**Default**: <code>None</code> |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>address_names_mode</code> | <code>[AddressNamesModeAmazonLocationServicePlacesApiOrStr](amazon_location_service/models/enums/address_names_mode_amazon_location_service_places_api.py) \| None</code> | Specifies how address names are returned. When set to Administrative, the service returns the official administrative names for address components. Administrative currently applies only to addresses in the United States.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GeoPlacesGetPlaceResponse](amazon_location_service/models/geo_places_get_place_response.py), [GetPlaceAmazonLocationServicePlacesApiErrorBody](amazon_location_service/errors/get_place_amazon_location_service_places_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GeoPlacesGetPlaceResponse](amazon_location_service/models/geo_places_get_place_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPlaceAmazonLocationServicePlacesApiErrorBody](amazon_location_service/errors/get_place_amazon_location_service_places_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoPlacesValidationException](amazon_location_service/models/geo_places_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_place_indexes(*, body: PlacesV0ListIndexesRequest | PlacesV0ListIndexesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPlaceIndexesResponse, ListPlaceIndexesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Places API V2 unless you require Grab data. ListPlaceIndexes is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Places API version 2 has a simplified interface that can be used without creating or managing place index resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Places V2 API Reference or the Developer Guide. Lists place index resources in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.places.with_raw_response.list_place_indexes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPlaceIndexesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPlaceIndexesErrorBody
```

**Async**

```python
result = await async_client.places.with_raw_response.list_place_indexes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPlaceIndexesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPlaceIndexesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PlacesV0ListIndexesRequest](amazon_location_service/models/places_v0_list_indexes_request.py) \| [PlacesV0ListIndexesRequestDict](amazon_location_service/models/places_v0_list_indexes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListPlaceIndexesResponse](amazon_location_service/models/list_place_indexes_response.py), [ListPlaceIndexesErrorBody](amazon_location_service/errors/list_place_indexes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPlaceIndexesResponse](amazon_location_service/models/list_place_indexes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPlaceIndexesErrorBody](amazon_location_service/errors/list_place_indexes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_place_index(index_name: str, *, body: PlacesV0IndexesRequestUpdatePlaceIndex | PlacesV0IndexesRequestUpdatePlaceIndexDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePlaceIndexResponse, UpdatePlaceIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Places API V2 unless you require Grab data. UpdatePlaceIndex is part of a previous Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Places API version 2 has a simplified interface that can be used without creating or managing place index resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Places V2 API Reference or the Developer Guide. Updates the specified properties of a given place index resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.places.with_raw_response.update_place_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePlaceIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePlaceIndexErrorBody
```

**Async**

```python
result = await async_client.places.with_raw_response.update_place_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePlaceIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePlaceIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>index_name</code> | <code>str</code> | The name of the place index resource to update. |
| <code>body</code> | <code>[PlacesV0IndexesRequestUpdatePlaceIndex](amazon_location_service/models/places_v0_indexes_request_update_place_index.py) \| [PlacesV0IndexesRequestUpdatePlaceIndexDict](amazon_location_service/models/places_v0_indexes_request_update_place_index.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[UpdatePlaceIndexResponse](amazon_location_service/models/update_place_index_response.py), [UpdatePlaceIndexErrorBody](amazon_location_service/errors/update_place_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePlaceIndexResponse](amazon_location_service/models/update_place_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePlaceIndexErrorBody](amazon_location_service/errors/update_place_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Positions

> Source: [Positions](amazon_location_service/apis/positions.py)

<details>
<summary><code>def batch_evaluate_geofences(collection_name: str, *, body: GeofencingV0CollectionsPositionsRequest | GeofencingV0CollectionsPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchEvaluateGeofencesResponse, BatchEvaluateGeofencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Evaluates device positions against the geofence geometries from a given geofence collection. This operation always returns an empty response because geofences are asynchronously evaluated. The evaluation determines if the device has entered or exited a geofenced area, and then publishes one of the following events to Amazon EventBridge: ENTER if Amazon Location determines that the tracked device has entered a geofenced area. EXIT if Amazon Location determines that the tracked device has exited a geofenced area. The last geofence that a device was observed within is tracked for 30 days after the most recent device position update. Geofence evaluation uses the given device position. It does not account for the optional Accuracy of a DevicePositionUpdate. The DeviceID is used as a string to represent the device. You do not need to have a Tracker associated with the DeviceID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.positions.with_raw_response.batch_evaluate_geofences("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchEvaluateGeofencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchEvaluateGeofencesErrorBody
```

**Async**

```python
result = await async_client.positions.with_raw_response.batch_evaluate_geofences("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchEvaluateGeofencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchEvaluateGeofencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>collection_name</code> | <code>str</code> | The geofence collection used in evaluating the position of devices against its geofences. |
| <code>body</code> | <code>[GeofencingV0CollectionsPositionsRequest](amazon_location_service/models/geofencing_v0_collections_positions_request.py) \| [GeofencingV0CollectionsPositionsRequestDict](amazon_location_service/models/geofencing_v0_collections_positions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[BatchEvaluateGeofencesResponse](amazon_location_service/models/batch_evaluate_geofences_response.py), [BatchEvaluateGeofencesErrorBody](amazon_location_service/errors/batch_evaluate_geofences_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchEvaluateGeofencesResponse](amazon_location_service/models/batch_evaluate_geofences_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchEvaluateGeofencesErrorBody](amazon_location_service/errors/batch_evaluate_geofences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_device_position2(tracker_name: str, *, body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchUpdateDevicePositionResponse, BatchUpdateDevicePosition2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads position update data for one or more devices to a tracker resource (up to 10 devices per batch). Amazon Location uses the data when it reports the last known device position and position history. Amazon Location retains location data for 30 days. Position updates are handled based on the PositionFiltering property of the tracker. When PositionFiltering is set to TimeBased, updates are evaluated against linked geofence collections, and location data is stored at a maximum of one position per 30 second interval. If your update frequency is more often than every 30 seconds, only one update per 30 seconds is stored for each unique device ID. When PositionFiltering is set to DistanceBased filtering, location data is stored and evaluated against linked geofence collections only if the device has moved more than 30 m (98.4 ft). When PositionFiltering is set to AccuracyBased filtering, location data is stored and evaluated against linked geofence collections only if the device has moved more than the measured accuracy. For example, if two consecutive updates from a device have a horizontal accuracy of 5 m and 10 m, the second update is neither stored or evaluated if the device has

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.positions.with_raw_response.batch_update_device_position2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateDevicePosition2ErrorBody
```

**Async**

```python
result = await async_client.positions.with_raw_response.batch_update_device_position2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateDevicePosition2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource to update. |
| <code>body</code> | <code>[TrackingV0TrackersPositionsRequest](amazon_location_service/models/tracking_v0_trackers_positions_request.py) \| [TrackingV0TrackersPositionsRequestDict](amazon_location_service/models/tracking_v0_trackers_positions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[BatchUpdateDevicePositionResponse](amazon_location_service/models/batch_update_device_position_response.py), [BatchUpdateDevicePosition2ErrorBody](amazon_location_service/errors/batch_update_device_position2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchUpdateDevicePositionResponse](amazon_location_service/models/batch_update_device_position_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchUpdateDevicePosition2ErrorBody](amazon_location_service/errors/batch_update_device_position2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device_position(tracker_name: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDevicePositionResponse, GetDevicePositionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a device's most recent position according to its sample time. Device positions are deleted after 30 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.positions.with_raw_response.get_device_position("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicePositionErrorBody
```

**Async**

```python
result = await async_client.positions.with_raw_response.get_device_position(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevicePositionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The tracker resource receiving the position update. |
| <code>device_id</code> | <code>str</code> | The device whose position you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[GetDevicePositionResponse](amazon_location_service/models/get_device_position_response.py), [GetDevicePositionErrorBody](amazon_location_service/errors/get_device_position_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDevicePositionResponse](amazon_location_service/models/get_device_position_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDevicePositionErrorBody](amazon_location_service/errors/get_device_position_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_device_position(tracker_name: str, *, body: TrackingV0TrackersPositionsVerifyRequest | TrackingV0TrackersPositionsVerifyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VerifyDevicePositionResponse, VerifyDevicePositionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verifies the integrity of the device's position by determining if it was reported behind a proxy, and by comparing it to an inferred position estimated based on the device's state. The Location Integrity SDK provides enhanced features related to device verification, and it is available for use by request. To get access to the SDK, contact Sales Support.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.positions.with_raw_response.verify_device_position("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VerifyDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyDevicePositionErrorBody
```

**Async**

```python
result = await async_client.positions.with_raw_response.verify_device_position("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VerifyDevicePositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyDevicePositionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource to be associated with verification request. |
| <code>body</code> | <code>[TrackingV0TrackersPositionsVerifyRequest](amazon_location_service/models/tracking_v0_trackers_positions_verify_request.py) \| [TrackingV0TrackersPositionsVerifyRequestDict](amazon_location_service/models/tracking_v0_trackers_positions_verify_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[VerifyDevicePositionResponse](amazon_location_service/models/verify_device_position_response.py), [VerifyDevicePositionErrorBody](amazon_location_service/errors/verify_device_position_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VerifyDevicePositionResponse](amazon_location_service/models/verify_device_position_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[VerifyDevicePositionErrorBody](amazon_location_service/errors/verify_device_position_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Routes

> Source: [Routes](amazon_location_service/apis/routes.py)

<details>
<summary><code>def calculate_routes(*, key: str | None = None, body: V2RoutesRequest | V2RoutesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CalculateRoutesResponse, CalculateRoutesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

CalculateRoutes computes routes given the following required parameters: Origin and Destination. For more information, see Calculate routes in the Amazon Location Service Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.calculate_routes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalculateRoutesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateRoutesErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.calculate_routes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalculateRoutesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CalculateRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key</code> | <code>str \| None</code> | Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be provided when making a request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2RoutesRequest](amazon_location_service/models/v2_routes_request.py) \| [V2RoutesRequestDict](amazon_location_service/models/v2_routes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CalculateRoutesResponse](amazon_location_service/models/calculate_routes_response.py), [CalculateRoutesErrorBody](amazon_location_service/errors/calculate_routes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CalculateRoutesResponse](amazon_location_service/models/calculate_routes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CalculateRoutesErrorBody](amazon_location_service/errors/calculate_routes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[GeoRoutesValidationException](amazon_location_service/models/geo_routes_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_route_calculator(*, body: RoutesV0CalculatorsRequest | RoutesV0CalculatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRouteCalculatorResponse, CreateRouteCalculatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Routes API V2 unless you require Grab data. CreateRouteCalculator is part of a previous Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Creates a route calculator resource in your Amazon Web Services account. You can send requests to a route calculator resource to estimate travel time, distance, and get directions. A route calculator sources traffic and road network data from your chosen data provider. If your application is tracking or routing assets you use in your business, such as deliv

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.create_route_calculator()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRouteCalculatorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRouteCalculatorErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.create_route_calculator()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRouteCalculatorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRouteCalculatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RoutesV0CalculatorsRequest](amazon_location_service/models/routes_v0_calculators_request.py) \| [RoutesV0CalculatorsRequestDict](amazon_location_service/models/routes_v0_calculators_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CreateRouteCalculatorResponse](amazon_location_service/models/create_route_calculator_response.py), [CreateRouteCalculatorErrorBody](amazon_location_service/errors/create_route_calculator_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRouteCalculatorResponse](amazon_location_service/models/create_route_calculator_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRouteCalculatorErrorBody](amazon_location_service/errors/create_route_calculator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_location_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_route_calculator(calculator_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteRouteCalculatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Routes API V2 unless you require Grab data. DeleteRouteCalculator is part of a previous Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Deletes a route calculator resource from your Amazon Web Services account. This operation deletes the resource permanently.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.delete_route_calculator("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteCalculatorErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.delete_route_calculator("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteCalculatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calculator_name</code> | <code>str</code> | The name of the route calculator resource to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteRouteCalculatorErrorBody](amazon_location_service/errors/delete_route_calculator_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRouteCalculatorErrorBody](amazon_location_service/errors/delete_route_calculator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_route_calculator(calculator_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeRouteCalculatorResponse, DescribeRouteCalculatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Routes API V2 unless you require Grab data. DescribeRouteCalculator is part of a previous Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Retrieves the route calculator resource details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.describe_route_calculator("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRouteCalculatorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRouteCalculatorErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.describe_route_calculator("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRouteCalculatorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRouteCalculatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calculator_name</code> | <code>str</code> | The name of the route calculator resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[DescribeRouteCalculatorResponse](amazon_location_service/models/describe_route_calculator_response.py), [DescribeRouteCalculatorErrorBody](amazon_location_service/errors/describe_route_calculator_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeRouteCalculatorResponse](amazon_location_service/models/describe_route_calculator_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeRouteCalculatorErrorBody](amazon_location_service/errors/describe_route_calculator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_route_calculators(*, body: RoutesV0ListCalculatorsRequest | RoutesV0ListCalculatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRouteCalculatorsResponse, ListRouteCalculatorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Routes API V2 unless you require Grab data. ListRouteCalculators is part of a previous Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Lists route calculator resources in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.list_route_calculators()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRouteCalculatorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRouteCalculatorsErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.list_route_calculators()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRouteCalculatorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRouteCalculatorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RoutesV0ListCalculatorsRequest](amazon_location_service/models/routes_v0_list_calculators_request.py) \| [RoutesV0ListCalculatorsRequestDict](amazon_location_service/models/routes_v0_list_calculators_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListRouteCalculatorsResponse](amazon_location_service/models/list_route_calculators_response.py), [ListRouteCalculatorsErrorBody](amazon_location_service/errors/list_route_calculators_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRouteCalculatorsResponse](amazon_location_service/models/list_route_calculators_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRouteCalculatorsErrorBody](amazon_location_service/errors/list_route_calculators_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_route_calculator(calculator_name: str, *, body: RoutesV0CalculatorsRequestUpdateRouteCalculator | RoutesV0CalculatorsRequestUpdateRouteCalculatorDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRouteCalculatorResponse, UpdateRouteCalculatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the Routes API V2 unless you require Grab data. UpdateRouteCalculator is part of a previous Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Routes API version 2 has a simplified interface that can be used without creating or managing route calculator resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Routes V2 API Reference or the Developer Guide. Updates the specified properties for a given route calculator resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.update_route_calculator("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRouteCalculatorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRouteCalculatorErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.update_route_calculator("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRouteCalculatorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRouteCalculatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calculator_name</code> | <code>str</code> | The name of the route calculator resource to update. |
| <code>body</code> | <code>[RoutesV0CalculatorsRequestUpdateRouteCalculator](amazon_location_service/models/routes_v0_calculators_request_update_route_calculator.py) \| [RoutesV0CalculatorsRequestUpdateRouteCalculatorDict](amazon_location_service/models/routes_v0_calculators_request_update_route_calculator.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[UpdateRouteCalculatorResponse](amazon_location_service/models/update_route_calculator_response.py), [UpdateRouteCalculatorErrorBody](amazon_location_service/errors/update_route_calculator_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRouteCalculatorResponse](amazon_location_service/models/update_route_calculator_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRouteCalculatorErrorBody](amazon_location_service/errors/update_route_calculator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_location_service/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of tags that are applied to the specified Amazon Location resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve. Format example: arn:aws:geo:region:account-id:resourcetype/ExampleResource |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListTagsForResourceResponse](amazon_location_service/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_location_service/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_location_service/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_location_service/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified Amazon Location Service resource. Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only resources with certain tag values. You can use the TagResource operation with an Amazon Location Service resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the tags already associated with the resource. If you specify a tag key that's already associated with the resource, the new tag value that you specify replaces the previous value for that tag. You can associate up to 50 tags with a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource whose tags you want to update. Format example: arn:aws:geo:region:account-id:resourcetype/ExampleResource |
| <code>body</code> | <code>[TagsRequest](amazon_location_service/models/tags_request.py) \| [TagsRequestDict](amazon_location_service/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_location_service/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_location_service/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified Amazon Location resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource from which you want to remove tags. Format example: arn:aws:geo:region:account-id:resourcetype/ExampleResource |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The list of tag keys to remove from the specified resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_location_service/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_location_service/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tracking

> Source: [Tracking](amazon_location_service/apis/tracking.py)

<details>
<summary><code>def create_tracker2(*, body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateTrackerResponse, CreateTracker2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and historical location of devices.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tracking.with_raw_response.create_tracker2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTrackerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTracker2ErrorBody
```

**Async**

```python
result = await async_client.tracking.with_raw_response.create_tracker2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTrackerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTracker2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TrackingV0TrackersRequest](amazon_location_service/models/tracking_v0_trackers_request.py) \| [TrackingV0TrackersRequestDict](amazon_location_service/models/tracking_v0_trackers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[CreateTrackerResponse](amazon_location_service/models/create_tracker_response.py), [CreateTracker2ErrorBody](amazon_location_service/errors/create_tracker2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateTrackerResponse](amazon_location_service/models/create_tracker_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTracker2ErrorBody](amazon_location_service/errors/create_tracker2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_location_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_location_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_tracker(tracker_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteTrackerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a tracker resource from your Amazon Web Services account. This operation deletes the resource permanently. If the tracker resource is in use, you may encounter an error. Make sure that the target resource isn't a dependency for your applications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tracking.with_raw_response.delete_tracker("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrackerErrorBody
```

**Async**

```python
result = await async_client.tracking.with_raw_response.delete_tracker("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrackerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteTrackerErrorBody](amazon_location_service/errors/delete_tracker_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteTrackerErrorBody](amazon_location_service/errors/delete_tracker_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_tracker(tracker_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeTrackerResponse, DescribeTrackerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the tracker resource details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tracking.with_raw_response.describe_tracker("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeTrackerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrackerErrorBody
```

**Async**

```python
result = await async_client.tracking.with_raw_response.describe_tracker("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeTrackerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrackerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[DescribeTrackerResponse](amazon_location_service/models/describe_tracker_response.py), [DescribeTrackerErrorBody](amazon_location_service/errors/describe_tracker_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeTrackerResponse](amazon_location_service/models/describe_tracker_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeTrackerErrorBody](amazon_location_service/errors/describe_tracker_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_trackers2(*, body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTrackersResponse, ListTrackers2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists tracker resources in your Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tracking.with_raw_response.list_trackers2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrackersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrackers2ErrorBody
```

**Async**

```python
result = await async_client.tracking.with_raw_response.list_trackers2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTrackersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrackers2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TrackingV0ListTrackersRequest](amazon_location_service/models/tracking_v0_list_trackers_request.py) \| [TrackingV0ListTrackersRequestDict](amazon_location_service/models/tracking_v0_list_trackers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[ListTrackersResponse](amazon_location_service/models/list_trackers_response.py), [ListTrackers2ErrorBody](amazon_location_service/errors/list_trackers2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTrackersResponse](amazon_location_service/models/list_trackers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTrackers2ErrorBody](amazon_location_service/errors/list_trackers2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_tracker(tracker_name: str, *, body: TrackingV0TrackersRequestUpdateTracker | TrackingV0TrackersRequestUpdateTrackerDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateTrackerResponse, UpdateTrackerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified properties of a given tracker resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tracking.with_raw_response.update_tracker("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateTrackerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrackerErrorBody
```

**Async**

```python
result = await async_client.tracking.with_raw_response.update_tracker("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateTrackerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTrackerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>tracker_name</code> | <code>str</code> | The name of the tracker resource to update. |
| <code>body</code> | <code>[TrackingV0TrackersRequestUpdateTracker](amazon_location_service/models/tracking_v0_trackers_request_update_tracker.py) \| [TrackingV0TrackersRequestUpdateTrackerDict](amazon_location_service/models/tracking_v0_trackers_request_update_tracker.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_location_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_location_service/core/results.py)&#91;[UpdateTrackerResponse](amazon_location_service/models/update_tracker_response.py), [UpdateTrackerErrorBody](amazon_location_service/errors/update_tracker_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateTrackerResponse](amazon_location_service/models/update_tracker_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateTrackerErrorBody](amazon_location_service/errors/update_tracker_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_location_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_location_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_location_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_location_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_location_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_location_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

