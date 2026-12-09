from __future__ import annotations

from typing import Any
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
from ..errors.batch_update_device_position_error import (
    BatchUpdateDevicePositionErrorBody,
    batch_update_device_position_error_mapper,
)
from ..errors.create_map_error import CreateMapErrorBody, create_map_error_mapper
from ..errors.create_tracker_error import CreateTrackerErrorBody, create_tracker_error_mapper
from ..errors.delete_map_error import DeleteMapErrorBody, delete_map_error_mapper
from ..errors.describe_map_error import DescribeMapErrorBody, describe_map_error_mapper
from ..errors.list_maps_error import ListMapsErrorBody, list_maps_error_mapper
from ..errors.list_trackers_error import ListTrackersErrorBody, list_trackers_error_mapper
from ..errors.search_place_index_for_text_error import (
    SearchPlaceIndexForTextErrorBody,
    search_place_index_for_text_error_mapper,
)
from ..errors.update_map_error import UpdateMapErrorBody, update_map_error_mapper
from ..models.batch_update_device_position_response import BatchUpdateDevicePositionResponse
from ..models.create_map_response import CreateMapResponse
from ..models.create_tracker_response import CreateTrackerResponse
from ..models.describe_map_response import DescribeMapResponse
from ..models.list_maps_response import ListMapsResponse
from ..models.list_trackers_response import ListTrackersResponse
from ..models.maps_v0_list_maps_request import MapsV0ListMapsRequest, MapsV0ListMapsRequestDict
from ..models.maps_v0_maps_request import MapsV0MapsRequest, MapsV0MapsRequestDict
from ..models.maps_v0_maps_request_update_map import MapsV0MapsRequestUpdateMap, MapsV0MapsRequestUpdateMapDict
from ..models.places_v0_indexes_search_text_request import (
    PlacesV0IndexesSearchTextRequest,
    PlacesV0IndexesSearchTextRequestDict,
)
from ..models.search_place_index_for_text_response import SearchPlaceIndexForTextResponse
from ..models.tracking_v0_list_trackers_request import TrackingV0ListTrackersRequest, TrackingV0ListTrackersRequestDict
from ..models.tracking_v0_trackers_positions_request import (
    TrackingV0TrackersPositionsRequest,
    TrackingV0TrackersPositionsRequestDict,
)
from ..models.tracking_v0_trackers_request import TrackingV0TrackersRequest, TrackingV0TrackersRequestDict
from ..models.update_map_response import UpdateMapResponse
from ..server.server import Server


class Maps:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MapsWithRawResponse(client, server, auth)

    def batch_update_device_position(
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
            self._with_raw_response.batch_update_device_position(
                tracker_name, body=body, request_options=request_options
            ),
        )

    def create_map(
        self,
        *,
        body: MapsV0MapsRequest | MapsV0MapsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMapResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. CreateMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Creates a
        map resource in your Amazon Web Services account, which provides map tiles of different styles sourced from
        global location data providers. If your application is tracking or routing assets you use in your business, such
        as delivery vehicles or employees, you must not use Esri as your geolocation provider. See section 82 of the
        Amazon Web Services service terms for more details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_map(body=body, request_options=request_options))

    def create_tracker(
        self,
        *,
        body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTrackerResponse:
        """Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and
        historical location of devices.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_tracker(body=body, request_options=request_options))

    def delete_map(self, map_name: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. DeleteMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Deletes a
        map resource from your Amazon Web Services account. This operation deletes the resource permanently. If the map
        is being used in an application, the map may not render.

        Args:
            map_name: The name of the map resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_map(map_name, request_options=request_options))

    def describe_map(
        self, map_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeMapResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. DescribeMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves
        the map resource details.

        Args:
            map_name: The name of the map resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_map(map_name, request_options=request_options))

    def list_maps(
        self,
        *,
        body: MapsV0ListMapsRequest | MapsV0ListMapsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMapsResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. ListMaps is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Lists map
        resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.list_maps(body=body, request_options=request_options))

    def list_trackers(
        self,
        *,
        body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTrackersResponse:
        """Lists tracker resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.list_trackers(body=body, request_options=request_options))

    def search_place_index_for_text(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchTextRequest | PlacesV0IndexesSearchTextRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchPlaceIndexForTextResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Geocode
        or SearchText unless you require Grab data. SearchPlaceIndexForText is part of a previous Amazon Location
        Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). The version 2 Geocode operation gives better results in the address geocoding use case, while the
        version 2 SearchText operation gives better results when searching for businesses and points of interest. If you
        are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found
        under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version
        2, we recommend you continue using API version 1 when using Grab. Geocodes free-form text, such as an address,
        name, city, or region to allow you to search for Places or points of interest. Optional parameters let you
        narrow your search results by bounding box or country, or bias your search toward a specific position on the
        globe. You can search for places near a given position using BiasPosition, or filter results within a bo

        Args:
            index_name: The name of the place index resource you want to use for the search.
            key: The optional API key to authorize the request.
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
            self._with_raw_response.search_place_index_for_text(
                index_name, key=key, body=body, request_options=request_options
            ),
        )

    def update_map(
        self,
        map_name: str,
        *,
        body: MapsV0MapsRequestUpdateMap | MapsV0MapsRequestUpdateMapDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateMapResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. UpdateMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Updates the
        specified properties of a given map resource.

        Args:
            map_name: The name of the map resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_map(map_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MapsWithRawResponse:
        return self._with_raw_response


class AsyncMaps:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMapsWithRawResponse(client, server, auth)

    async def batch_update_device_position(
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
            await self._with_raw_response.batch_update_device_position(
                tracker_name, body=body, request_options=request_options
            ),
        )

    async def create_map(
        self,
        *,
        body: MapsV0MapsRequest | MapsV0MapsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMapResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. CreateMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Creates a
        map resource in your Amazon Web Services account, which provides map tiles of different styles sourced from
        global location data providers. If your application is tracking or routing assets you use in your business, such
        as delivery vehicles or employees, you must not use Esri as your geolocation provider. See section 82 of the
        Amazon Web Services service terms for more details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_map(body=body, request_options=request_options))

    async def create_tracker(
        self,
        *,
        body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTrackerResponse:
        """Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and
        historical location of devices.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_tracker(body=body, request_options=request_options))

    async def delete_map(
        self, map_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. DeleteMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Deletes a
        map resource from your Amazon Web Services account. This operation deletes the resource permanently. If the map
        is being used in an application, the map may not render.

        Args:
            map_name: The name of the map resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_map(map_name, request_options=request_options))

    async def describe_map(
        self, map_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeMapResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. DescribeMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves
        the map resource details.

        Args:
            map_name: The name of the map resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_map(map_name, request_options=request_options))

    async def list_maps(
        self,
        *,
        body: MapsV0ListMapsRequest | MapsV0ListMapsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMapsResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. ListMaps is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Lists map
        resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_maps(body=body, request_options=request_options))

    async def list_trackers(
        self,
        *,
        body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTrackersResponse:
        """Lists tracker resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_trackers(body=body, request_options=request_options))

    async def search_place_index_for_text(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchTextRequest | PlacesV0IndexesSearchTextRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchPlaceIndexForTextResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Geocode
        or SearchText unless you require Grab data. SearchPlaceIndexForText is part of a previous Amazon Location
        Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). The version 2 Geocode operation gives better results in the address geocoding use case, while the
        version 2 SearchText operation gives better results when searching for businesses and points of interest. If you
        are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found
        under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version
        2, we recommend you continue using API version 1 when using Grab. Geocodes free-form text, such as an address,
        name, city, or region to allow you to search for Places or points of interest. Optional parameters let you
        narrow your search results by bounding box or country, or bias your search toward a specific position on the
        globe. You can search for places near a given position using BiasPosition, or filter results within a bo

        Args:
            index_name: The name of the place index resource you want to use for the search.
            key: The optional API key to authorize the request.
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
            await self._with_raw_response.search_place_index_for_text(
                index_name, key=key, body=body, request_options=request_options
            ),
        )

    async def update_map(
        self,
        map_name: str,
        *,
        body: MapsV0MapsRequestUpdateMap | MapsV0MapsRequestUpdateMapDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateMapResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. UpdateMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Updates the
        specified properties of a given map resource.

        Args:
            map_name: The name of the map resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_map(map_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMapsWithRawResponse:
        return self._with_raw_response


class MapsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_update_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateDevicePositionResponse, BatchUpdateDevicePositionErrorBody]:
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
            error_mapper=batch_update_device_position_error_mapper,
            request_options=request_options,
        )

    def create_map(
        self,
        *,
        body: MapsV0MapsRequest | MapsV0MapsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMapResponse, CreateMapErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. CreateMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Creates a
        map resource in your Amazon Web Services account, which provides map tiles of different styles sourced from
        global location data providers. If your application is tracking or routing assets you use in your business, such
        as delivery vehicles or employees, you must not use Esri as your geolocation provider. See section 82 of the
        Amazon Web Services service terms for more details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/maps/v0/maps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MapsV0MapsRequest | MapsV0MapsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMapResponse],
            error_mapper=create_map_error_mapper,
            request_options=request_options,
        )

    def create_tracker(
        self,
        *,
        body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTrackerResponse, CreateTrackerErrorBody]:
        """Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and
        historical location of devices.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTrackerResponse],
            error_mapper=create_tracker_error_mapper,
            request_options=request_options,
        )

    def delete_map(
        self, map_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMapErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. DeleteMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Deletes a
        map resource from your Amazon Web Services account. This operation deletes the resource permanently. If the map
        is being used in an application, the map may not render.

        Args:
            map_name: The name of the map resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/maps/v0/maps/{MapName}"),
            path_params=[param[str]("MapName", map_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_map_error_mapper,
            request_options=request_options,
        )

    def describe_map(
        self, map_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeMapResponse, DescribeMapErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. DescribeMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves
        the map resource details.

        Args:
            map_name: The name of the map resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}"),
            path_params=[param[str]("MapName", map_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeMapResponse],
            error_mapper=describe_map_error_mapper,
            request_options=request_options,
        )

    def list_maps(
        self,
        *,
        body: MapsV0ListMapsRequest | MapsV0ListMapsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMapsResponse, ListMapsErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. ListMaps is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Lists map
        resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/maps/v0/list-maps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MapsV0ListMapsRequest | MapsV0ListMapsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMapsResponse],
            error_mapper=list_maps_error_mapper,
            request_options=request_options,
        )

    def list_trackers(
        self,
        *,
        body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrackersResponse, ListTrackersErrorBody]:
        """Lists tracker resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/list-trackers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTrackersResponse],
            error_mapper=list_trackers_error_mapper,
            request_options=request_options,
        )

    def search_place_index_for_text(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchTextRequest | PlacesV0IndexesSearchTextRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchPlaceIndexForTextResponse, SearchPlaceIndexForTextErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Geocode
        or SearchText unless you require Grab data. SearchPlaceIndexForText is part of a previous Amazon Location
        Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). The version 2 Geocode operation gives better results in the address geocoding use case, while the
        version 2 SearchText operation gives better results when searching for businesses and points of interest. If you
        are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found
        under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version
        2, we recommend you continue using API version 1 when using Grab. Geocodes free-form text, such as an address,
        name, city, or region to allow you to search for Places or points of interest. Optional parameters let you
        narrow your search results by bounding box or country, or bias your search toward a specific position on the
        globe. You can search for places near a given position using BiasPosition, or filter results within a bo

        Args:
            index_name: The name of the place index resource you want to use for the search.
            key: The optional API key to authorize the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/places/v0/indexes/{IndexName}/search/text"),
            path_params=[param[str]("IndexName", index_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0IndexesSearchTextRequest | PlacesV0IndexesSearchTextRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchPlaceIndexForTextResponse],
            error_mapper=search_place_index_for_text_error_mapper,
            request_options=request_options,
        )

    def update_map(
        self,
        map_name: str,
        *,
        body: MapsV0MapsRequestUpdateMap | MapsV0MapsRequestUpdateMapDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMapResponse, UpdateMapErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. UpdateMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Updates the
        specified properties of a given map resource.

        Args:
            map_name: The name of the map resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/maps/v0/maps/{MapName}"),
            path_params=[param[str]("MapName", map_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MapsV0MapsRequestUpdateMap | MapsV0MapsRequestUpdateMapDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateMapResponse],
            error_mapper=update_map_error_mapper,
            request_options=request_options,
        )


class AsyncMapsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_update_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersPositionsRequest | TrackingV0TrackersPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateDevicePositionResponse, BatchUpdateDevicePositionErrorBody]:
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
            error_mapper=batch_update_device_position_error_mapper,
            request_options=request_options,
        )

    async def create_map(
        self,
        *,
        body: MapsV0MapsRequest | MapsV0MapsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMapResponse, CreateMapErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. CreateMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Creates a
        map resource in your Amazon Web Services account, which provides map tiles of different styles sourced from
        global location data providers. If your application is tracking or routing assets you use in your business, such
        as delivery vehicles or employees, you must not use Esri as your geolocation provider. See section 82 of the
        Amazon Web Services service terms for more details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/maps/v0/maps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MapsV0MapsRequest | MapsV0MapsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMapResponse],
            error_mapper=create_map_error_mapper,
            request_options=request_options,
        )

    async def create_tracker(
        self,
        *,
        body: TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTrackerResponse, CreateTrackerErrorBody]:
        """Creates a tracker resource in your Amazon Web Services account, which lets you retrieve current and
        historical location of devices.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersRequest | TrackingV0TrackersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTrackerResponse],
            error_mapper=create_tracker_error_mapper,
            request_options=request_options,
        )

    async def delete_map(
        self, map_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMapErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. DeleteMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Deletes a
        map resource from your Amazon Web Services account. This operation deletes the resource permanently. If the map
        is being used in an application, the map may not render.

        Args:
            map_name: The name of the map resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/maps/v0/maps/{MapName}"),
            path_params=[param[str]("MapName", map_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_map_error_mapper,
            request_options=request_options,
        )

    async def describe_map(
        self, map_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeMapResponse, DescribeMapErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. DescribeMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Retrieves
        the map resource details.

        Args:
            map_name: The name of the map resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}"),
            path_params=[param[str]("MapName", map_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeMapResponse],
            error_mapper=describe_map_error_mapper,
            request_options=request_options,
        )

    async def list_maps(
        self,
        *,
        body: MapsV0ListMapsRequest | MapsV0ListMapsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMapsResponse, ListMapsErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. ListMaps is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Lists map
        resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/maps/v0/list-maps"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MapsV0ListMapsRequest | MapsV0ListMapsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMapsResponse],
            error_mapper=list_maps_error_mapper,
            request_options=request_options,
        )

    async def list_trackers(
        self,
        *,
        body: TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrackersResponse, ListTrackersErrorBody]:
        """Lists tracker resources in your Amazon Web Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/list-trackers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0ListTrackersRequest | TrackingV0ListTrackersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTrackersResponse],
            error_mapper=list_trackers_error_mapper,
            request_options=request_options,
        )

    async def search_place_index_for_text(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchTextRequest | PlacesV0IndexesSearchTextRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchPlaceIndexForTextResponse, SearchPlaceIndexForTextErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Geocode
        or SearchText unless you require Grab data. SearchPlaceIndexForText is part of a previous Amazon Location
        Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). The version 2 Geocode operation gives better results in the address geocoding use case, while the
        version 2 SearchText operation gives better results when searching for businesses and points of interest. If you
        are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API version 2 is found
        under geo-places or geo_places, not under location. Since Grab is not yet fully supported in Places API version
        2, we recommend you continue using API version 1 when using Grab. Geocodes free-form text, such as an address,
        name, city, or region to allow you to search for Places or points of interest. Optional parameters let you
        narrow your search results by bounding box or country, or bias your search toward a specific position on the
        globe. You can search for places near a given position using BiasPosition, or filter results within a bo

        Args:
            index_name: The name of the place index resource you want to use for the search.
            key: The optional API key to authorize the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/places/v0/indexes/{IndexName}/search/text"),
            path_params=[param[str]("IndexName", index_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0IndexesSearchTextRequest | PlacesV0IndexesSearchTextRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchPlaceIndexForTextResponse],
            error_mapper=search_place_index_for_text_error_mapper,
            request_options=request_options,
        )

    async def update_map(
        self,
        map_name: str,
        *,
        body: MapsV0MapsRequestUpdateMap | MapsV0MapsRequestUpdateMapDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMapResponse, UpdateMapErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to the Maps
        API V2 unless you require Grab data. UpdateMap is part of a previous Amazon Location Service Maps API (version
        1) which has been superseded by a more intuitive, powerful, and complete API (version 2). The Maps API version 2
        has a simplified interface that can be used without creating or managing map resources. If you are using an AWS
        SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under location.
        Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API version 1 when
        using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer Guide. Updates the
        specified properties of a given map resource.

        Args:
            map_name: The name of the map resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/maps/v0/maps/{MapName}"),
            path_params=[param[str]("MapName", map_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MapsV0MapsRequestUpdateMap | MapsV0MapsRequestUpdateMapDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateMapResponse],
            error_mapper=update_map_error_mapper,
            request_options=request_options,
        )
