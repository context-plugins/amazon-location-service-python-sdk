from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.batch_evaluate_geofences_error import (
    BatchEvaluateGeofencesErrorBody,
    batch_evaluate_geofences_error_mapper,
)
from ..errors.batch_update_device_position2_error import (
    BatchUpdateDevicePosition2ErrorBody,
    batch_update_device_position2_error_mapper,
)
from ..errors.get_device_position_error import GetDevicePositionErrorBody, get_device_position_error_mapper
from ..errors.verify_device_position_error import VerifyDevicePositionErrorBody, verify_device_position_error_mapper
from ..models.batch_evaluate_geofences_response import BatchEvaluateGeofencesResponse
from ..models.batch_update_device_position_response import BatchUpdateDevicePositionResponse
from ..models.geofencing_v0_collections_positions_request import (
    GeofencingV0CollectionsPositionsRequest,
    GeofencingV0CollectionsPositionsRequestDict,
)
from ..models.get_device_position_response import GetDevicePositionResponse
from ..models.tracking_v0_trackers_positions_request import (
    TrackingV0TrackersPositionsRequest,
    TrackingV0TrackersPositionsRequestDict,
)
from ..models.tracking_v0_trackers_positions_verify_request import (
    TrackingV0TrackersPositionsVerifyRequest,
    TrackingV0TrackersPositionsVerifyRequestDict,
)
from ..models.verify_device_position_response import VerifyDevicePositionResponse
from ..server.server import Server


class Positions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PositionsWithRawResponse(client, server, auth)

    def batch_evaluate_geofences(
        self,
        collection_name: str,
        *,
        body: GeofencingV0CollectionsPositionsRequest | GeofencingV0CollectionsPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchEvaluateGeofencesResponse:
        """Evaluates device positions against the geofence geometries from a given geofence collection. This operation
        always returns an empty response because geofences are asynchronously evaluated. The evaluation determines if
        the device has entered or exited a geofenced area, and then publishes one of the following events to Amazon
        EventBridge: ENTER if Amazon Location determines that the tracked device has entered a geofenced area. EXIT if
        Amazon Location determines that the tracked device has exited a geofenced area. The last geofence that a device
        was observed within is tracked for 30 days after the most recent device position update. Geofence evaluation
        uses the given device position. It does not account for the optional Accuracy of a DevicePositionUpdate. The
        DeviceID is used as a string to represent the device. You do not need to have a Tracker associated with the
        DeviceID.

        Args:
            collection_name: The geofence collection used in evaluating the position of devices against its geofences.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_evaluate_geofences(
                collection_name, body=body, request_options=request_options
            ),
        )

    def batch_update_device_position2(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpdateDevicePositionResponse:
        """Uploads position update data for one or more devices to a tracker resource (up to 10 devices per batch).
        Amazon Location uses the data when it reports the last known device position and position history. Amazon
        Location retains location data for 30 days. Position updates are handled based on the PositionFiltering property
        of the tracker. When PositionFiltering is set to TimeBased, updates are evaluated against linked geofence
        collections, and location data is stored at a maximum of one position per 30 second interval. If your update
        frequency is more often than every 30 seconds, only one update per 30 seconds is stored for each unique device
        ID. When PositionFiltering is set to DistanceBased filtering, location data is stored and evaluated against
        linked geofence collections only if the device has moved more than 30 m (98.4 ft). When PositionFiltering is set
        to AccuracyBased filtering, location data is stored and evaluated against linked geofence collections only if
        the device has moved more than the measured accuracy. For example, if two consecutive updates from a device have
        a horizontal accuracy of 5 m and 10 m, the second update is neither stored or evaluated if the device has

        Args:
            tracker_name: The name of the tracker resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_update_device_position2(
                tracker_name, body=body, request_options=request_options
            ),
        )

    def get_device_position(
        self, tracker_name: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDevicePositionResponse:
        """Retrieves a device's most recent position according to its sample time. Device positions are deleted after 30
        days.

        Args:
            tracker_name: The tracker resource receiving the position update.
            device_id: The device whose position you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_device_position(tracker_name, device_id, request_options=request_options)
        )

    def verify_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsVerifyRequest | TrackingV0TrackersPositionsVerifyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> VerifyDevicePositionResponse:
        """Verifies the integrity of the device's position by determining if it was reported behind a proxy, and by
        comparing it to an inferred position estimated based on the device's state. The Location Integrity SDK provides
        enhanced features related to device verification, and it is available for use by request. To get access to the
        SDK, contact Sales Support.

        Args:
            tracker_name: The name of the tracker resource to be associated with verification request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.verify_device_position(tracker_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PositionsWithRawResponse:
        return self._with_raw_response


class AsyncPositions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPositionsWithRawResponse(client, server, auth)

    async def batch_evaluate_geofences(
        self,
        collection_name: str,
        *,
        body: GeofencingV0CollectionsPositionsRequest | GeofencingV0CollectionsPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchEvaluateGeofencesResponse:
        """Evaluates device positions against the geofence geometries from a given geofence collection. This operation
        always returns an empty response because geofences are asynchronously evaluated. The evaluation determines if
        the device has entered or exited a geofenced area, and then publishes one of the following events to Amazon
        EventBridge: ENTER if Amazon Location determines that the tracked device has entered a geofenced area. EXIT if
        Amazon Location determines that the tracked device has exited a geofenced area. The last geofence that a device
        was observed within is tracked for 30 days after the most recent device position update. Geofence evaluation
        uses the given device position. It does not account for the optional Accuracy of a DevicePositionUpdate. The
        DeviceID is used as a string to represent the device. You do not need to have a Tracker associated with the
        DeviceID.

        Args:
            collection_name: The geofence collection used in evaluating the position of devices against its geofences.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_evaluate_geofences(
                collection_name, body=body, request_options=request_options
            ),
        )

    async def batch_update_device_position2(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpdateDevicePositionResponse:
        """Uploads position update data for one or more devices to a tracker resource (up to 10 devices per batch).
        Amazon Location uses the data when it reports the last known device position and position history. Amazon
        Location retains location data for 30 days. Position updates are handled based on the PositionFiltering property
        of the tracker. When PositionFiltering is set to TimeBased, updates are evaluated against linked geofence
        collections, and location data is stored at a maximum of one position per 30 second interval. If your update
        frequency is more often than every 30 seconds, only one update per 30 seconds is stored for each unique device
        ID. When PositionFiltering is set to DistanceBased filtering, location data is stored and evaluated against
        linked geofence collections only if the device has moved more than 30 m (98.4 ft). When PositionFiltering is set
        to AccuracyBased filtering, location data is stored and evaluated against linked geofence collections only if
        the device has moved more than the measured accuracy. For example, if two consecutive updates from a device have
        a horizontal accuracy of 5 m and 10 m, the second update is neither stored or evaluated if the device has

        Args:
            tracker_name: The name of the tracker resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_update_device_position2(
                tracker_name, body=body, request_options=request_options
            ),
        )

    async def get_device_position(
        self, tracker_name: str, device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDevicePositionResponse:
        """Retrieves a device's most recent position according to its sample time. Device positions are deleted after 30
        days.

        Args:
            tracker_name: The tracker resource receiving the position update.
            device_id: The device whose position you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_device_position(tracker_name, device_id, request_options=request_options)
        )

    async def verify_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsVerifyRequest | TrackingV0TrackersPositionsVerifyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> VerifyDevicePositionResponse:
        """Verifies the integrity of the device's position by determining if it was reported behind a proxy, and by
        comparing it to an inferred position estimated based on the device's state. The Location Integrity SDK provides
        enhanced features related to device verification, and it is available for use by request. To get access to the
        SDK, contact Sales Support.

        Args:
            tracker_name: The name of the tracker resource to be associated with verification request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.verify_device_position(
                tracker_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPositionsWithRawResponse:
        return self._with_raw_response


class PositionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_evaluate_geofences(
        self,
        collection_name: str,
        *,
        body: GeofencingV0CollectionsPositionsRequest | GeofencingV0CollectionsPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchEvaluateGeofencesResponse, BatchEvaluateGeofencesErrorBody]:
        """Evaluates device positions against the geofence geometries from a given geofence collection. This operation
        always returns an empty response because geofences are asynchronously evaluated. The evaluation determines if
        the device has entered or exited a geofenced area, and then publishes one of the following events to Amazon
        EventBridge: ENTER if Amazon Location determines that the tracked device has entered a geofenced area. EXIT if
        Amazon Location determines that the tracked device has exited a geofenced area. The last geofence that a device
        was observed within is tracked for 30 days after the most recent device position update. Geofence evaluation
        uses the given device position. It does not account for the optional Accuracy of a DevicePositionUpdate. The
        DeviceID is used as a string to represent the device. You do not need to have a Tracker associated with the
        DeviceID.

        Args:
            collection_name: The geofence collection used in evaluating the position of devices against its geofences.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/positions"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsPositionsRequest | GeofencingV0CollectionsPositionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchEvaluateGeofencesResponse],
            error_mapper=batch_evaluate_geofences_error_mapper,
            request_options=request_options,
        )

    def batch_update_device_position2(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateDevicePositionResponse, BatchUpdateDevicePosition2ErrorBody]:
        """Uploads position update data for one or more devices to a tracker resource (up to 10 devices per batch).
        Amazon Location uses the data when it reports the last known device position and position history. Amazon
        Location retains location data for 30 days. Position updates are handled based on the PositionFiltering property
        of the tracker. When PositionFiltering is set to TimeBased, updates are evaluated against linked geofence
        collections, and location data is stored at a maximum of one position per 30 second interval. If your update
        frequency is more often than every 30 seconds, only one update per 30 seconds is stored for each unique device
        ID. When PositionFiltering is set to DistanceBased filtering, location data is stored and evaluated against
        linked geofence collections only if the device has moved more than 30 m (98.4 ft). When PositionFiltering is set
        to AccuracyBased filtering, location data is stored and evaluated against linked geofence collections only if
        the device has moved more than the measured accuracy. For example, if two consecutive updates from a device have
        a horizontal accuracy of 5 m and 10 m, the second update is neither stored or evaluated if the device has

        Args:
            tracker_name: The name of the tracker resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/positions"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchUpdateDevicePositionResponse],
            error_mapper=batch_update_device_position2_error_mapper,
            request_options=request_options,
        )

    def get_device_position(
        self, tracker_name: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDevicePositionResponse, GetDevicePositionErrorBody]:
        """Retrieves a device's most recent position according to its sample time. Device positions are deleted after 30
        days.

        Args:
            tracker_name: The tracker resource receiving the position update.
            device_id: The device whose position you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/tracking/v0/trackers/{TrackerName}/devices/{DeviceId}/positions/latest"
            ),
            path_params=[param[str]("TrackerName", tracker_name), param[str]("DeviceId", device_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDevicePositionResponse],
            error_mapper=get_device_position_error_mapper,
            request_options=request_options,
        )

    def verify_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsVerifyRequest | TrackingV0TrackersPositionsVerifyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[VerifyDevicePositionResponse, VerifyDevicePositionErrorBody]:
        """Verifies the integrity of the device's position by determining if it was reported behind a proxy, and by
        comparing it to an inferred position estimated based on the device's state. The Location Integrity SDK provides
        enhanced features related to device verification, and it is available for use by request. To get access to the
        SDK, contact Sales Support.

        Args:
            tracker_name: The name of the tracker resource to be associated with verification request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/positions/verify"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TrackingV0TrackersPositionsVerifyRequest | TrackingV0TrackersPositionsVerifyRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[VerifyDevicePositionResponse],
            error_mapper=verify_device_position_error_mapper,
            request_options=request_options,
        )


class AsyncPositionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_evaluate_geofences(
        self,
        collection_name: str,
        *,
        body: GeofencingV0CollectionsPositionsRequest | GeofencingV0CollectionsPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchEvaluateGeofencesResponse, BatchEvaluateGeofencesErrorBody]:
        """Evaluates device positions against the geofence geometries from a given geofence collection. This operation
        always returns an empty response because geofences are asynchronously evaluated. The evaluation determines if
        the device has entered or exited a geofenced area, and then publishes one of the following events to Amazon
        EventBridge: ENTER if Amazon Location determines that the tracked device has entered a geofenced area. EXIT if
        Amazon Location determines that the tracked device has exited a geofenced area. The last geofence that a device
        was observed within is tracked for 30 days after the most recent device position update. Geofence evaluation
        uses the given device position. It does not account for the optional Accuracy of a DevicePositionUpdate. The
        DeviceID is used as a string to represent the device. You do not need to have a Tracker associated with the
        DeviceID.

        Args:
            collection_name: The geofence collection used in evaluating the position of devices against its geofences.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/positions"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsPositionsRequest | GeofencingV0CollectionsPositionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchEvaluateGeofencesResponse],
            error_mapper=batch_evaluate_geofences_error_mapper,
            request_options=request_options,
        )

    async def batch_update_device_position2(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateDevicePositionResponse, BatchUpdateDevicePosition2ErrorBody]:
        """Uploads position update data for one or more devices to a tracker resource (up to 10 devices per batch).
        Amazon Location uses the data when it reports the last known device position and position history. Amazon
        Location retains location data for 30 days. Position updates are handled based on the PositionFiltering property
        of the tracker. When PositionFiltering is set to TimeBased, updates are evaluated against linked geofence
        collections, and location data is stored at a maximum of one position per 30 second interval. If your update
        frequency is more often than every 30 seconds, only one update per 30 seconds is stored for each unique device
        ID. When PositionFiltering is set to DistanceBased filtering, location data is stored and evaluated against
        linked geofence collections only if the device has moved more than 30 m (98.4 ft). When PositionFiltering is set
        to AccuracyBased filtering, location data is stored and evaluated against linked geofence collections only if
        the device has moved more than the measured accuracy. For example, if two consecutive updates from a device have
        a horizontal accuracy of 5 m and 10 m, the second update is neither stored or evaluated if the device has

        Args:
            tracker_name: The name of the tracker resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/positions"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchUpdateDevicePositionResponse],
            error_mapper=batch_update_device_position2_error_mapper,
            request_options=request_options,
        )

    async def get_device_position(
        self, tracker_name: str, device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDevicePositionResponse, GetDevicePositionErrorBody]:
        """Retrieves a device's most recent position according to its sample time. Device positions are deleted after 30
        days.

        Args:
            tracker_name: The tracker resource receiving the position update.
            device_id: The device whose position you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/tracking/v0/trackers/{TrackerName}/devices/{DeviceId}/positions/latest"
            ),
            path_params=[param[str]("TrackerName", tracker_name), param[str]("DeviceId", device_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDevicePositionResponse],
            error_mapper=get_device_position_error_mapper,
            request_options=request_options,
        )

    async def verify_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsVerifyRequest | TrackingV0TrackersPositionsVerifyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[VerifyDevicePositionResponse, VerifyDevicePositionErrorBody]:
        """Verifies the integrity of the device's position by determining if it was reported behind a proxy, and by
        comparing it to an inferred position estimated based on the device's state. The Location Integrity SDK provides
        enhanced features related to device verification, and it is available for use by request. To get access to the
        SDK, contact Sales Support.

        Args:
            tracker_name: The name of the tracker resource to be associated with verification request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/positions/verify"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TrackingV0TrackersPositionsVerifyRequest | TrackingV0TrackersPositionsVerifyRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[VerifyDevicePositionResponse],
            error_mapper=verify_device_position_error_mapper,
            request_options=request_options,
        )
