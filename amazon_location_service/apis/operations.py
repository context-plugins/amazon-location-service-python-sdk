from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.associate_tracker_consumer_error import (
    AssociateTrackerConsumerErrorBody,
    associate_tracker_consumer_error_mapper,
)
from ..errors.autocomplete_error import AutocompleteErrorBody, autocomplete_error_mapper
from ..errors.batch_delete_device_position_history_error import (
    BatchDeleteDevicePositionHistoryErrorBody,
    batch_delete_device_position_history_error_mapper,
)
from ..errors.batch_delete_geofence_error import BatchDeleteGeofenceErrorBody, batch_delete_geofence_error_mapper
from ..errors.batch_get_device_position_error import (
    BatchGetDevicePositionErrorBody,
    batch_get_device_position_error_mapper,
)
from ..errors.batch_put_geofence_error import BatchPutGeofenceErrorBody, batch_put_geofence_error_mapper
from ..errors.calculate_isolines_error import CalculateIsolinesErrorBody, calculate_isolines_error_mapper
from ..errors.calculate_route_error import CalculateRouteErrorBody, calculate_route_error_mapper
from ..errors.calculate_route_matrix_amazon_location_service_operations_api_error import (
    CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody,
    calculate_route_matrix_amazon_location_service_operations_api_error_mapper,
)
from ..errors.calculate_route_matrix_error import CalculateRouteMatrixErrorBody, calculate_route_matrix_error_mapper
from ..errors.disassociate_tracker_consumer_error import (
    DisassociateTrackerConsumerErrorBody,
    disassociate_tracker_consumer_error_mapper,
)
from ..errors.forecast_geofence_events_error import (
    ForecastGeofenceEventsErrorBody,
    forecast_geofence_events_error_mapper,
)
from ..errors.geocode_error import GeocodeErrorBody, geocode_error_mapper
from ..errors.get_device_position_history_error import (
    GetDevicePositionHistoryErrorBody,
    get_device_position_history_error_mapper,
)
from ..errors.get_geofence_error import GetGeofenceErrorBody, get_geofence_error_mapper
from ..errors.get_map_glyphs_error import GetMapGlyphsErrorBody, get_map_glyphs_error_mapper
from ..errors.get_map_sprites_error import GetMapSpritesErrorBody, get_map_sprites_error_mapper
from ..errors.get_map_style_descriptor_error import (
    GetMapStyleDescriptorErrorBody,
    get_map_style_descriptor_error_mapper,
)
from ..errors.get_map_tile_error import GetMapTileErrorBody, get_map_tile_error_mapper
from ..errors.get_static_map_error import GetStaticMapErrorBody, get_static_map_error_mapper
from ..errors.get_tile_error import GetTileErrorBody, get_tile_error_mapper
from ..errors.list_device_positions_error import ListDevicePositionsErrorBody, list_device_positions_error_mapper
from ..errors.list_geofences_error import ListGeofencesErrorBody, list_geofences_error_mapper
from ..errors.list_tracker_consumers_error import ListTrackerConsumersErrorBody, list_tracker_consumers_error_mapper
from ..errors.optimize_waypoints_error import OptimizeWaypointsErrorBody, optimize_waypoints_error_mapper
from ..errors.put_geofence_error import PutGeofenceErrorBody, put_geofence_error_mapper
from ..errors.reverse_geocode_error import ReverseGeocodeErrorBody, reverse_geocode_error_mapper
from ..errors.search_nearby_error import SearchNearbyErrorBody, search_nearby_error_mapper
from ..errors.search_place_index_for_position_error import (
    SearchPlaceIndexForPositionErrorBody,
    search_place_index_for_position_error_mapper,
)
from ..errors.search_place_index_for_suggestions_error import (
    SearchPlaceIndexForSuggestionsErrorBody,
    search_place_index_for_suggestions_error_mapper,
)
from ..errors.search_text_error import SearchTextErrorBody, search_text_error_mapper
from ..errors.snap_to_roads_error import SnapToRoadsErrorBody, snap_to_roads_error_mapper
from ..errors.suggest_error import SuggestErrorBody, suggest_error_mapper
from ..models.autocomplete_response import AutocompleteResponse
from ..models.batch_delete_device_position_history_response import BatchDeleteDevicePositionHistoryResponse
from ..models.batch_delete_geofence_response import BatchDeleteGeofenceResponse
from ..models.batch_get_device_position_response import BatchGetDevicePositionResponse
from ..models.batch_put_geofence_response import BatchPutGeofenceResponse
from ..models.calculate_isolines_response import CalculateIsolinesResponse
from ..models.calculate_route_matrix_response import CalculateRouteMatrixResponse
from ..models.calculate_route_response import CalculateRouteResponse
from ..models.enums.additional_feature import AdditionalFeatureOrStr
from ..models.enums.buildings import BuildingsOrStr
from ..models.enums.color_scheme import ColorSchemeOrStr
from ..models.enums.color_scheme_variant_nzclca import ColorSchemeVariantNzclcaOrStr
from ..models.enums.contour_density import ContourDensityOrStr
from ..models.enums.label_size import LabelSizeOrStr
from ..models.enums.poi_category import PoiCategoryOrStr
from ..models.enums.poi_density import PoiDensityOrStr
from ..models.enums.pois import PoisOrStr
from ..models.enums.scale_unit import ScaleUnitOrStr
from ..models.enums.style import StyleOrStr
from ..models.enums.style_get_static_map import StyleGetStaticMapOrStr
from ..models.enums.terrain import TerrainOrStr
from ..models.enums.traffic import TrafficOrStr
from ..models.enums.travel_mode import TravelModeOrStr
from ..models.enums.variant import VariantOrStr
from ..models.forecast_geofence_events_response import ForecastGeofenceEventsResponse
from ..models.geo_routes_calculate_route_matrix_response import GeoRoutesCalculateRouteMatrixResponse
from ..models.geocode_response import GeocodeResponse
from ..models.geofencing_v0_collections_delete_geofences_request import (
    GeofencingV0CollectionsDeleteGeofencesRequest,
    GeofencingV0CollectionsDeleteGeofencesRequestDict,
)
from ..models.geofencing_v0_collections_forecast_geofence_events_request import (
    GeofencingV0CollectionsForecastGeofenceEventsRequest,
    GeofencingV0CollectionsForecastGeofenceEventsRequestDict,
)
from ..models.geofencing_v0_collections_geofences_request import (
    GeofencingV0CollectionsGeofencesRequest,
    GeofencingV0CollectionsGeofencesRequestDict,
)
from ..models.geofencing_v0_collections_list_geofences_request import (
    GeofencingV0CollectionsListGeofencesRequest,
    GeofencingV0CollectionsListGeofencesRequestDict,
)
from ..models.geofencing_v0_collections_put_geofences_request import (
    GeofencingV0CollectionsPutGeofencesRequest,
    GeofencingV0CollectionsPutGeofencesRequestDict,
)
from ..models.get_device_position_history_response import GetDevicePositionHistoryResponse
from ..models.get_geofence_response import GetGeofenceResponse
from ..models.get_glyphs_response import GetGlyphsResponse
from ..models.get_map_glyphs_response import GetMapGlyphsResponse
from ..models.get_map_sprites_response import GetMapSpritesResponse
from ..models.get_map_style_descriptor_response import GetMapStyleDescriptorResponse
from ..models.get_map_tile_response import GetMapTileResponse
from ..models.get_sprites_response import GetSpritesResponse
from ..models.get_static_map_response import GetStaticMapResponse
from ..models.get_style_descriptor_response import GetStyleDescriptorResponse
from ..models.get_tile_response import GetTileResponse
from ..models.list_device_positions_response import ListDevicePositionsResponse
from ..models.list_geofences_response import ListGeofencesResponse
from ..models.list_tracker_consumers_response import ListTrackerConsumersResponse
from ..models.optimize_waypoints_response import OptimizeWaypointsResponse
from ..models.places_v0_indexes_search_position_request import (
    PlacesV0IndexesSearchPositionRequest,
    PlacesV0IndexesSearchPositionRequestDict,
)
from ..models.places_v0_indexes_search_suggestions_request import (
    PlacesV0IndexesSearchSuggestionsRequest,
    PlacesV0IndexesSearchSuggestionsRequestDict,
)
from ..models.put_geofence_response import PutGeofenceResponse
from ..models.reverse_geocode_response import ReverseGeocodeResponse
from ..models.routes_v0_calculators_calculate_route_matrix_request import (
    RoutesV0CalculatorsCalculateRouteMatrixRequest,
    RoutesV0CalculatorsCalculateRouteMatrixRequestDict,
)
from ..models.routes_v0_calculators_calculate_route_request import (
    RoutesV0CalculatorsCalculateRouteRequest,
    RoutesV0CalculatorsCalculateRouteRequestDict,
)
from ..models.search_nearby_response import SearchNearbyResponse
from ..models.search_place_index_for_position_response import SearchPlaceIndexForPositionResponse
from ..models.search_place_index_for_suggestions_response import SearchPlaceIndexForSuggestionsResponse
from ..models.search_text_response import SearchTextResponse
from ..models.snap_to_roads_response import SnapToRoadsResponse
from ..models.suggest_response import SuggestResponse
from ..models.tracking_v0_trackers_consumers_request import (
    TrackingV0TrackersConsumersRequest,
    TrackingV0TrackersConsumersRequestDict,
)
from ..models.tracking_v0_trackers_delete_positions_request import (
    TrackingV0TrackersDeletePositionsRequest,
    TrackingV0TrackersDeletePositionsRequestDict,
)
from ..models.tracking_v0_trackers_devices_list_positions_request import (
    TrackingV0TrackersDevicesListPositionsRequest,
    TrackingV0TrackersDevicesListPositionsRequestDict,
)
from ..models.tracking_v0_trackers_get_positions_request import (
    TrackingV0TrackersGetPositionsRequest,
    TrackingV0TrackersGetPositionsRequestDict,
)
from ..models.tracking_v0_trackers_list_consumers_request import (
    TrackingV0TrackersListConsumersRequest,
    TrackingV0TrackersListConsumersRequestDict,
)
from ..models.tracking_v0_trackers_list_positions_request import (
    TrackingV0TrackersListPositionsRequest,
    TrackingV0TrackersListPositionsRequestDict,
)
from ..models.v2_autocomplete_request import V2AutocompleteRequest, V2AutocompleteRequestDict
from ..models.v2_geocode_request import V2GeocodeRequest, V2GeocodeRequestDict
from ..models.v2_isolines_request import V2IsolinesRequest, V2IsolinesRequestDict
from ..models.v2_optimize_waypoints_request import V2OptimizeWaypointsRequest, V2OptimizeWaypointsRequestDict
from ..models.v2_reverse_geocode_request import V2ReverseGeocodeRequest, V2ReverseGeocodeRequestDict
from ..models.v2_route_matrix_request import V2RouteMatrixRequest, V2RouteMatrixRequestDict
from ..models.v2_search_nearby_request import V2SearchNearbyRequest, V2SearchNearbyRequestDict
from ..models.v2_search_text_request import V2SearchTextRequest, V2SearchTextRequestDict
from ..models.v2_snap_to_roads_request import V2SnapToRoadsRequest, V2SnapToRoadsRequestDict
from ..models.v2_suggest_request import V2SuggestRequest, V2SuggestRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_tracker_consumer(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersConsumersRequest | TrackingV0TrackersConsumersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates an association between a geofence collection and a tracker resource. This allows the tracker resource
        to communicate location data to the linked geofence collection. You can associate up to five geofence
        collections to each tracker resource. Currently not supported — Cross-account configurations, such as creating
        associations between a tracker resource in one account and a geofence collection in another account.

        Args:
            tracker_name: The name of the tracker resource to be associated with a geofence collection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_tracker_consumer(tracker_name, body=body, request_options=request_options)
        )

    def autocomplete(
        self,
        *,
        key: str | None = None,
        body: V2AutocompleteRequest | V2AutocompleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AutocompleteResponse:
        """Autocomplete completes potential places and addresses as the user types, based on the partial input. The API
        enhances the efficiency and accuracy of address by completing query based on a few entered keystrokes. It helps
        you by completing partial queries with valid address completion. Also, the API supports the filtering of results
        based on geographic location, country, or specific place types, and can be tailored using optional parameters
        like language and political views. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
        customers. For more information, see Autocomplete in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.autocomplete(key=key, body=body, request_options=request_options))

    def batch_delete_device_position_history(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersDeletePositionsRequest | TrackingV0TrackersDeletePositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteDevicePositionHistoryResponse:
        """Deletes the position history of one or more devices from a tracker resource.

        Args:
            tracker_name: The name of the tracker resource to delete the device position history from.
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
            self._with_raw_response.batch_delete_device_position_history(
                tracker_name, body=body, request_options=request_options
            ),
        )

    def batch_delete_geofence(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsDeleteGeofencesRequest | GeofencingV0CollectionsDeleteGeofencesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteGeofenceResponse:
        """Deletes a batch of geofences from a geofence collection. This operation deletes the resource permanently.

        Args:
            collection_name: The geofence collection storing the geofences to be deleted.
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
            self._with_raw_response.batch_delete_geofence(collection_name, body=body, request_options=request_options)
        )

    def batch_get_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersGetPositionsRequest | TrackingV0TrackersGetPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetDevicePositionResponse:
        """Lists the latest device positions for requested devices.

        Args:
            tracker_name: The tracker resource retrieving the device position.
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
            self._with_raw_response.batch_get_device_position(tracker_name, body=body, request_options=request_options)
        )

    def batch_put_geofence(
        self,
        collection_name: str,
        *,
        body: GeofencingV0CollectionsPutGeofencesRequest | GeofencingV0CollectionsPutGeofencesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchPutGeofenceResponse:
        """A batch request for storing geofence geometries into a given geofence collection, or updates the geometry of
        an existing geofence if a geofence ID is included in the request.

        Args:
            collection_name: The geofence collection storing the geofences.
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
            self._with_raw_response.batch_put_geofence(collection_name, body=body, request_options=request_options)
        )

    def calculate_isolines(
        self,
        *,
        key: str | None = None,
        body: V2IsolinesRequest | V2IsolinesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalculateIsolinesResponse:
        """Calculates areas that can be reached within specified time or distance thresholds from a given point. For
        example, you can use this operation to determine the area within a 30-minute drive of a store location, find
        neighborhoods within walking distance of a school, or identify delivery zones based on drive time. Isolines
        (also known as isochrones for time-based calculations) are useful for various applications including: Service
        area visualization - Show customers the area you can serve within promised delivery times Site selection -
        Analyze potential business locations based on population within travel distance Site selection - Determine areas
        that can be reached within specified response times Route preferences such as avoiding toll roads or ferries are
        treated as preferences rather than absolute restrictions. If a viable route cannot be calculated while honoring
        all preferences, some may be ignored. For more information, see Calculate isolines in the Amazon Location
        Service Developer Guide.

        Args:
            key: An Amazon Location Service API Key with access to this action. If omitted, the request must be signed
                using Signature Version 4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.calculate_isolines(key=key, body=body, request_options=request_options))

    def calculate_route(
        self,
        calculator_name: str,
        *,
        key: str | None = None,
        body: RoutesV0CalculatorsCalculateRouteRequest | RoutesV0CalculatorsCalculateRouteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalculateRouteResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to
        CalculateRoutes or CalculateIsolines unless you require Grab data. CalculateRoute is part of a previous Amazon
        Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete
        API (version 2). The version 2 CalculateRoutes operation gives better results for point-to-point routing, while
        the version 2 CalculateIsolines operation adds support for calculating service areas and travel time envelopes.
        If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2
        is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API
        version 2, we recommend you continue using API version 1 when using Grab. Calculates a route given the following
        required parameters: DeparturePosition and DestinationPosition. Requires that you first create a route
        calculator resource. By default, a request that doesn't specify a departure time uses the best time of day to
        travel with the best traffic conditions when calculating the route. Additional options include: Specifyi

        Args:
            calculator_name: The name of the route calculator resource that you want to use to calculate the route.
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
            self._with_raw_response.calculate_route(
                calculator_name, key=key, body=body, request_options=request_options
            ),
        )

    def calculate_route_matrix(
        self,
        calculator_name: str,
        *,
        key: str | None = None,
        body: (
            RoutesV0CalculatorsCalculateRouteMatrixRequest | RoutesV0CalculatorsCalculateRouteMatrixRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalculateRouteMatrixResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2
        CalculateRouteMatrix unless you require Grab data. This version of CalculateRouteMatrix is part of a previous
        Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and
        complete API (version 2). The version 2 CalculateRouteMatrix operation gives better results for matrix routing
        calculations. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes
        API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported
        in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Routes V2 API Reference or the Developer Guide. Calculates a route matrix given the following
        required parameters: DeparturePositions and DestinationPositions. CalculateRouteMatrix calculates routes and
        returns the travel time and travel distance from each departure position to each destination position in the
        request. For example, given departure positions A and B, and destination positions X and Y, Calcu

        Args:
            calculator_name: The name of the route calculator resource that you want to use to calculate the route
                matrix.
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
            self._with_raw_response.calculate_route_matrix(
                calculator_name, key=key, body=body, request_options=request_options
            ),
        )

    def calculate_route_matrix_amazon_location_service_operations_api(
        self,
        *,
        key: str | None = None,
        body: V2RouteMatrixRequest | V2RouteMatrixRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GeoRoutesCalculateRouteMatrixResponse:
        """Use CalculateRouteMatrix to compute results for all pairs of Origins to Destinations. Each row corresponds to
        one entry in Origins. Each entry in the row corresponds to the route from that entry in Origins to an entry in
        Destinations positions. For more information, see Calculate route matrix in the Amazon Location Service
        Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.calculate_route_matrix_amazon_location_service_operations_api(
                key=key, body=body, request_options=request_options
            ),
        )

    def disassociate_tracker_consumer(
        self, tracker_name: str, consumer_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the association between a tracker resource and a geofence collection. Once you unlink a tracker
        resource from a geofence collection, the tracker positions will no longer be automatically evaluated against
        geofences.

        Args:
            tracker_name: The name of the tracker resource to be dissociated from the consumer.
            consumer_arn: The Amazon Resource Name (ARN) for the geofence collection to be disassociated from the
                tracker resource. Used when you need to specify a resource across all Amazon Web Services. Format
                example: arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollectionConsumer
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_tracker_consumer(
                tracker_name, consumer_arn, request_options=request_options
            ),
        )

    def forecast_geofence_events(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsForecastGeofenceEventsRequest
            | GeofencingV0CollectionsForecastGeofenceEventsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ForecastGeofenceEventsResponse:
        """This action forecasts future geofence events that are likely to occur within a specified time horizon if a
        device continues moving at its current speed. Each forecasted event is associated with a geofence from a
        provided geofence collection. A forecast event can have one of the following states: ENTER: The device position
        is outside the referenced geofence, but the device may cross into the geofence during the forecasting time
        horizon if it maintains its current speed. EXIT: The device position is inside the referenced geofence, but the
        device may leave the geofence during the forecasted time horizon if the device maintains it's current speed.
        IDLE:The device is inside the geofence, and it will remain inside the geofence through the end of the time
        horizon if the device maintains it's current speed. Heading direction is not considered in the current version.
        The API takes a conservative approach and includes events that can occur for any heading.

        Args:
            collection_name: The name of the geofence collection.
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
            self._with_raw_response.forecast_geofence_events(
                collection_name, body=body, request_options=request_options
            ),
        )

    def geocode(
        self,
        *,
        key: str | None = None,
        body: V2GeocodeRequest | V2GeocodeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GeocodeResponse:
        """Geocode converts a textual address or place into geographic coordinates. You can obtain geographic
        coordinates, address component, and other related information. It supports flexible queries, including free-form
        text or structured queries with components like street names, postal codes, and regions. The Geocode API can
        also provide additional features such as time zone information and the inclusion of political views. Not
        supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more information, see Geocode
        in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.geocode(key=key, body=body, request_options=request_options))

    def get_device_position_history(
        self,
        tracker_name: str,
        device_id: str,
        *,
        body: (
            TrackingV0TrackersDevicesListPositionsRequest | TrackingV0TrackersDevicesListPositionsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDevicePositionHistoryResponse:
        """Retrieves the device position history from a tracker resource within a specified range of time. Device
        positions are deleted after 30 days.

        Args:
            tracker_name: The tracker resource receiving the request for the device position history.
            device_id: The device whose position history you want to retrieve.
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
            self._with_raw_response.get_device_position_history(
                tracker_name, device_id, body=body, request_options=request_options
            ),
        )

    def get_geofence(
        self, collection_name: str, geofence_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGeofenceResponse:
        """Retrieves the geofence details from a geofence collection. The returned geometry will always match the
        geometry format used when the geofence was created.

        Args:
            collection_name: The geofence collection storing the target geofence.
            geofence_id: The geofence you're retrieving details for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_geofence(collection_name, geofence_id, request_options=request_options)
        )

    def get_glyphs(
        self, font_stack: str, font_unicode_range: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGlyphsResponse:
        """GetGlyphs returns the map's glyphs. For more information, see Style labels with glyphs in the Amazon Location
        Service Developer Guide.

        Args:
            font_stack: Name of the FontStack to retrieve. Example: Amazon Ember Bold,Noto Sans Bold. The supported font
                stacks are as follows: Amazon Ember Bold Amazon Ember Bold Italic Amazon Ember Bold,Noto Sans Bold
                Amazon Ember Bold,Noto Sans Bold,Noto Sans Arabic Bold Amazon Ember Condensed RC BdItalic Amazon Ember
                Condensed RC Bold Amazon Ember Condensed RC Bold Italic Amazon Ember Condensed RC Bold,Noto Sans Bold
                Amazon Ember Condensed RC Bold,Noto Sans Bold,Noto Sans Arabic Condensed Bold Amazon Ember Condensed RC
                Light Amazon Ember Condensed RC Light Italic Amazon Ember Condensed RC LtItalic Amazon Ember Co
            font_unicode_range: A Unicode range of characters to download glyphs for. This must be aligned to multiples
                of 256. Example: 0-255.pbf
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_glyphs(font_stack, font_unicode_range, request_options=request_options)
        )

    def get_map_glyphs(
        self,
        map_name: str,
        font_stack: str,
        font_unicode_range: str,
        *,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMapGlyphsResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetGlyphs
        unless you require Grab data. GetMapGlyphs is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetGlyphs
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves glyphs used to display labels on a map.

        Args:
            map_name: The map resource associated with the glyph ﬁle.
            font_stack: A comma-separated list of fonts to load glyphs from in order of preference. For example, Noto
                Sans Regular, Arial Unicode. Valid font stacks for Esri styles: VectorEsriDarkGrayCanvas – Ubuntu Medium
                Italic | Ubuntu Medium | Ubuntu Italic | Ubuntu Regular | Ubuntu Bold VectorEsriLightGrayCanvas – Ubuntu
                Italic | Ubuntu Regular | Ubuntu Light | Ubuntu Bold VectorEsriTopographic – Noto Sans Italic | Noto
                Sans Regular | Noto Sans Bold | Noto Serif Regular | Roboto Condensed Light Italic VectorEsriStreets –
                Arial Regular | Arial Italic | Arial Bold VectorEsriNavigation – Arial Regular | Arial Itali
            font_unicode_range: A Unicode range of characters to download glyphs for. Each response will contain 256
                characters. For example, 0–255 includes all characters from range U+0000 to 00FF. Must be aligned to
                multiples of 256.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_map_glyphs(
                map_name, font_stack, font_unicode_range, key=key, request_options=request_options
            ),
        )

    def get_map_sprites(
        self,
        map_name: str,
        file_name: str,
        *,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMapSpritesResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetSprites
        unless you require Grab data. GetMapSprites is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetSprites
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves the sprite sheet corresponding to a map resource. The sprite sheet is a PNG image paired with a
        JSON document describing the offsets of individual icons that will be displayed on a rendered map.

        Args:
            map_name: The map resource associated with the sprite ﬁle.
            file_name: The name of the sprite ﬁle. Use the following ﬁle names for the sprite sheet: sprites.png
                sprites@2x.png for high pixel density displays For the JSON document containing image offsets. Use the
                following ﬁle names: sprites.json sprites@2x.json for high pixel density displays
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_map_sprites(map_name, file_name, key=key, request_options=request_options)
        )

    def get_map_style_descriptor(
        self, map_name: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetMapStyleDescriptorResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to
        GetStyleDescriptor unless you require Grab data. GetMapStyleDescriptor is part of a previous Amazon Location
        Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version
        2). The version 2 GetStyleDescriptor operation gives a better user experience and is compatible with the
        remainder of the V2 Maps API. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is
        found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version
        2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps
        V2 API Reference or the Developer Guide. Retrieves the map style descriptor from a map resource. The style
        descriptor contains speciﬁcations on how features render on a map. For example, what data to display, what order
        to display the data in, and the style for the data. Style descriptors follow the Mapbox Style Specification.

        Args:
            map_name: The map resource to retrieve the style descriptor from.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_map_style_descriptor(map_name, key=key, request_options=request_options)
        )

    def get_map_tile(
        self,
        map_name: str,
        z: str,
        x: str,
        y: str,
        *,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMapTileResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetTile
        unless you require Grab data. GetMapTile is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetTile
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves a vector data tile from the map resource. Map tiles are used by clients to render a map.
        they're addressed using a grid arrangement with an X coordinate, Y coordinate, and Z (zoom) level. The origin
        (0, 0) is the top left of the map. Increasing the zoom level by 1 doubles both the X and Y dimensions, so a tile
        containing data for the entire world at (0/0/0) will be split into 4 tiles at zoom 1 (1/0/0, 1/0/1, 1/1/0, 1/1

        Args:
            map_name: The map resource to retrieve the map tiles from.
            z: The zoom value for the map tile.
            x: The X axis value for the map tile.
            y: The Y axis value for the map tile.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_map_tile(map_name, z, x, y, key=key, request_options=request_options))

    def get_sprites(
        self,
        file_name: str,
        style: StyleOrStr,
        color_scheme: ColorSchemeOrStr,
        variant: VariantOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSpritesResponse:
        r"""GetSprites returns the map's sprites. For more information, see Style iconography with sprites in the Amazon
        Location Service Developer Guide.

        Args:
            file_name: Sprites API: The name of the sprite ﬁle to retrieve, following pattern sprites(@2x)?\.(png|json).
                Example: sprites.png
            style: Style specifies the desired map style for the Sprites APIs.
            color_scheme: Sets the color tone for the map sprites, such as dark and light. Example: Light Default value:
                Light Valid values for ColorScheme are case sensitive.
            variant: Optimizes map styles for specific use case or industry. You can choose allowed variant only with
                Standard map style. Example: Default Valid values for Variant are case sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_sprites(
                file_name, style, color_scheme, variant, request_options=request_options
            ),
        )

    def get_static_map(
        self,
        file_name: str,
        height: int,
        width: int,
        *,
        bounding_box: str | None = None,
        bounded_positions: str | None = None,
        center: str | None = None,
        color_scheme: ColorSchemeVariantNzclcaOrStr | None = None,
        compact_overlay: str | None = None,
        crop_labels: bool | None = None,
        geojson_overlay: str | None = None,
        key: str | None = None,
        label_size: LabelSizeOrStr | None = None,
        lang: str | None = None,
        padding: int | None = None,
        political_view: str | None = None,
        pois: PoisOrStr | None = None,
        radius: int | None = None,
        scale_unit: ScaleUnitOrStr | None = None,
        style: StyleGetStaticMapOrStr | None = None,
        zoom: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStaticMapResponse:
        """GetStaticMap provides high-quality static map images with customizable options. You can modify the map's
        appearance and overlay additional information. It's an ideal solution for applications requiring tailored static
        map snapshots. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more
        information, see the following topics in the Amazon Location Service Developer Guide: Static maps Customize
        static maps Overlay on the static map

        Args:
            file_name: The map scaling parameter to size the image, icons, and labels. It follows the pattern of
                ^map(@2x)?$. Example: map, map@2x
            height: Specifies the height of the map image.
            width: Specifies the width of the map image.
            bounding_box: Takes in two pairs of coordinates in World Geodetic System (WGS 84) format: [longitude,
                latitude], denoting south-westerly and north-easterly edges of the image. The underlying area becomes
                the view of the image. Example: -123.17075,49.26959,-123.08125,49.31429
            bounded_positions: Takes in two or more pair of coordinates in World Geodetic System (WGS 84) format:
                [longitude, latitude], with each coordinate separated by a comma. The API will generate an image to
                encompass all of the provided coordinates. Cannot be used with Zoom and or Radius Example:
                97.170451,78.039098,99.045536,27.176178
            center: Takes in a pair of coordinates in World Geodetic System (WGS 84) format: [longitude, latitude],
                which becomes the center point of the image. This parameter requires that either zoom or radius is set.
                Cannot be used with Zoom and or Radius Example: 49.295,-123.108
            color_scheme: Sets the color tone for the map, such as dark and light. Example: Light Default value: Light
                Valid values for ColorScheme are case sensitive.
            compact_overlay: Takes in a string to draw geometries on the image. The input is a comma separated format as
                follows format: [Lon, Lat] Example:
                line:-122.407653,37.798557,-122.413291,37.802443;color=%23DD0000;width=7;outline-color=#00DD00;outline-width=5yd|point:-122.40572,37.80004;label=Fog
                Hill Market;size=large;text-color=%23DD0000;color=#EE4B2B Currently it supports the following geometry
                types: point, line and polygon. It does not support multiPoint , multiLine and multiPolgyon.
            crop_labels: It is a flag that takes in true or false. It prevents the labels that are on the edge of the
                image from being cut or obscured.
            geojson_overlay: Takes in a string to draw geometries on the image. The input is a valid GeoJSON collection
                object. Example: {"type":"FeatureCollection","features":
                [{"type":"Feature","geometry":{"type":"MultiPoint","coordinates":
                [[-90.076345,51.504107],[-0.074451,51.506892]]},"properties": {"color":"#00DD00"}}]}
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            label_size: Overrides the label size auto-calculated by FileName. Takes in one of the values - Small or
                Large.
            lang: Specifies the language on the map labels using the BCP 47 language tag, limited to ISO 639-1
                two-letter language codes. If the specified language data isn't available for the map image, the labels
                will default to the regional primary language. Supported codes: ar as az be bg bn bs ca cs cy da de el
                en es et eu fi fo fr ga gl gn gu he hi hr hu hy id is it ja ka kk km kn ko ky lt lv mk ml mr ms mt my nl
                no or pa pl pt ro ru sk sl sq sr sv ta te th tr uk uz vi zh
            padding: Applies additional space (in pixels) around overlay feature to prevent them from being cut or
                obscured. Value for max and min is determined by: Min: 1 Max: min(height, width)/4 Example: 100
            political_view: Specifies the political view, using ISO 3166-2 or ISO 3166-3 country code format. The
                following political views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice
                Field and Tierra Del Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands
                EGY: Egypt's view on Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi
                Triangle MAR: Morocco's view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the
                Halaib Triangle SRB: Serbia's view on Kosovo, Vukovar, and Sarengrad Islands SUR: Suriname's view on the
                Co
            pois: Determines if the result image will display icons representing points of interest on the map.
            radius: Used with center parameter, it specifies the zoom of the image where you can control it on a
                granular level. Takes in any value &gt;= 1. Example: 1500 Cannot be used with Zoom. Unit: Meters
            scale_unit: Displays a scale on the bottom right of the map image with the unit specified in the input.
                Example: KilometersMiles, Miles, Kilometers, MilesKilometers
            style: Style specifies the desired map style.
            zoom: Specifies the zoom level of the map image. Cannot be used with Radius.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoMapsValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_static_map(
                file_name,
                height,
                width,
                bounding_box=bounding_box,
                bounded_positions=bounded_positions,
                center=center,
                color_scheme=color_scheme,
                compact_overlay=compact_overlay,
                crop_labels=crop_labels,
                geojson_overlay=geojson_overlay,
                key=key,
                label_size=label_size,
                lang=lang,
                padding=padding,
                political_view=political_view,
                pois=pois,
                radius=radius,
                scale_unit=scale_unit,
                style=style,
                zoom=zoom,
                request_options=request_options,
            ),
        )

    def get_style_descriptor(
        self,
        style: StyleOrStr,
        *,
        color_scheme: ColorSchemeVariantNzclcaOrStr | None = None,
        political_view: str | None = None,
        terrain: TerrainOrStr | None = None,
        contour_density: ContourDensityOrStr | None = None,
        traffic: TrafficOrStr | None = None,
        travel_modes: list[TravelModeOrStr] | None = None,
        buildings: BuildingsOrStr | None = None,
        poi_density: PoiDensityOrStr | None = None,
        poi_categories: list[PoiCategoryOrStr] | None = None,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStyleDescriptorResponse:
        """GetStyleDescriptor returns information about the style. For more information, see Style dynamic maps in the
        Amazon Location Service Developer Guide.

        Args:
            style: Style specifies the desired map style. For GrabMaps customers, ap-southeast-1 and ap-southeast-5
                regions support only the Standard and Monochrome values.
            color_scheme: Sets the color tone for the map, such as dark and light. Example: Light Default value: Light
                Valid values for ColorScheme are case sensitive.
            political_view: Specifies the political view using ISO 3166-2 or ISO 3166-3 country code format. Not
                supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. The following political
                views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice Field and Tierra Del
                Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands EGY: Egypt's view on
                Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi Triangle MAR: Morocco's
                view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the Halaib Triangle SRB: Serb
            terrain: Adjusts how physical terrain details are rendered on the map. Not supported in ap-southeast-1 and
                ap-southeast-5 regions for GrabMaps customers. The following terrain styles are currently supported:
                Hillshade: Displays the physical terrain details through shading and highlighting of elevation change
                and geographic features. Terrain3D: Displays physical terrain details and elevations as a
                three-dimensional model. Hillshade is valid only for the Standard and Monochrome map styles.
            contour_density: Displays the shape and steepness of terrain features using elevation lines. The density
                value controls how densely the available contour line information is rendered on the map. Not supported
                in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid for all map
                styles except Satellite.
            traffic: Displays real-time traffic information overlay on map, such as incident events and flow events. Not
                supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid
                for all map styles except Satellite.
            travel_modes: Renders additional map information relevant to selected travel modes. Information for multiple
                travel modes can be displayed simultaneously, although this increases the overall information density
                rendered on the map. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
                This parameter is valid for all map styles except Satellite.
            buildings: Adjusts how building details are rendered on the map. The following building styles are currently
                supported: Buildings3D: Displays buildings as three-dimensional extrusions on the map. Buildings3D is
                valid only for the Standard and Monochrome map styles.
            poi_density: Controls how densely points of interest are rendered on the map. The density value controls the
                zoom level at which each category of points of interest appears, and how quickly less prominent points
                of interest are revealed as you zoom in. Denser values display more points of interest at lower zoom
                levels. Use Off to hide all points of interest. When you omit this parameter, the map renders at Default
                density. The difference between density values is most noticeable at mid-range zoom levels. At high zoom
                levels, all density values converge on displaying every available point of interest. This
            poi_categories: Renders only the specified categories of points of interest. When you omit this parameter,
                the map renders all categories. The following categories are currently supported: FoodAndDrink
                Entertainment SightsAndMuseums Transportation Accommodations LeisureAndOutdoor Shopping
                BusinessAndServices FacilitiesAndBuildings Specify each category as a separate poi-categories query
                parameter. Duplicate values are rejected. This parameter has no effect when poi-density is set to Off,
                which hides all points of interest regardless of category. This parameter is valid only for the Standard
                and Hybrid map sty
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_style_descriptor(
                style,
                color_scheme=color_scheme,
                political_view=political_view,
                terrain=terrain,
                contour_density=contour_density,
                traffic=traffic,
                travel_modes=travel_modes,
                buildings=buildings,
                poi_density=poi_density,
                poi_categories=poi_categories,
                key=key,
                request_options=request_options,
            ),
        )

    def get_tile(
        self,
        tileset: str,
        z: str,
        x: str,
        y: str,
        *,
        additional_features: list[AdditionalFeatureOrStr] | None = None,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTileResponse:
        """GetTile returns a tile. Map tiles are used by clients to render a map. They're addressed using a grid
        arrangement with an X coordinate, Y coordinate, and Z (zoom) level. For more information, see Tiles in the
        Amazon Location Service Developer Guide.

        Args:
            tileset: Specifies the desired tile set. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions
                support only the vector.basemap value. Valid Values: raster.satellite | vector.basemap | vector.traffic
                | raster.dem
            z: The zoom value for the map tile.
            x: The X axis value for the map tile.
            y: The Y axis value for the map tile.
            additional_features: A list of optional additional parameters such as map styles that can be requested for
                each result. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``GeoMapsValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_tile(
                tileset, z, x, y, additional_features=additional_features, key=key, request_options=request_options
            ),
        )

    def list_device_positions(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersListPositionsRequest | TrackingV0TrackersListPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDevicePositionsResponse:
        """A batch request to retrieve all device positions.

        Args:
            tracker_name: The tracker resource containing the requested devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_device_positions(tracker_name, body=body, request_options=request_options)
        )

    def list_geofences(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsListGeofencesRequest | GeofencingV0CollectionsListGeofencesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGeofencesResponse:
        """Lists geofences stored in a given geofence collection.

        Args:
            collection_name: The name of the geofence collection storing the list of geofences.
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
            self._with_raw_response.list_geofences(collection_name, body=body, request_options=request_options)
        )

    def list_tracker_consumers(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersListConsumersRequest | TrackingV0TrackersListConsumersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTrackerConsumersResponse:
        """Lists geofence collections currently associated to the given tracker resource.

        Args:
            tracker_name: The tracker resource whose associated geofence collections you want to list.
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
            self._with_raw_response.list_tracker_consumers(tracker_name, body=body, request_options=request_options)
        )

    def optimize_waypoints(
        self,
        *,
        key: str | None = None,
        body: V2OptimizeWaypointsRequest | V2OptimizeWaypointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> OptimizeWaypointsResponse:
        """OptimizeWaypoints calculates the optimal order to travel between a set of waypoints to minimize either the
        travel time or the distance travelled during the journey, based on road network restrictions and the traffic
        pattern data. For more information, see Optimize waypoints in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.optimize_waypoints(key=key, body=body, request_options=request_options))

    def put_geofence(
        self,
        collection_name: str,
        geofence_id: str,
        *,
        body: GeofencingV0CollectionsGeofencesRequest | GeofencingV0CollectionsGeofencesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutGeofenceResponse:
        """Stores a geofence geometry in a given geofence collection, or updates the geometry of an existing geofence if
        a geofence ID is included in the request.

        Args:
            collection_name: The geofence collection to store the geofence in.
            geofence_id: An identifier for the geofence. For example, ExampleGeofence-1.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_geofence(
                collection_name, geofence_id, body=body, request_options=request_options
            ),
        )

    def reverse_geocode(
        self,
        *,
        key: str | None = None,
        body: V2ReverseGeocodeRequest | V2ReverseGeocodeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReverseGeocodeResponse:
        """ReverseGeocode converts geographic coordinates into a human-readable address or place. You can obtain address
        component, and other related information such as place type, category, street information. The Reverse Geocode
        API supports filtering to on place type so that you can refine result based on your need. Also, The Reverse
        Geocode API can also provide additional features such as time zone information and the inclusion of political
        views. For more information, see Reverse Geocode in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.reverse_geocode(key=key, body=body, request_options=request_options))

    def search_nearby(
        self,
        *,
        key: str | None = None,
        body: V2SearchNearbyRequest | V2SearchNearbyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchNearbyResponse:
        """SearchNearby queries for points of interest within a radius from a central coordinates, returning place
        results with optional filters such as categories, business chains, food types and more. The API returns details
        such as a place name, address, phone, category, food type, contact, opening hours. Also, the API can return
        phonemes, time zones and more based on requested parameters. Not supported in ap-southeast-1 and ap-southeast-5
        regions for GrabMaps customers. For more information, see Search Nearby in the Amazon Location Service Developer
        Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.search_nearby(key=key, body=body, request_options=request_options))

    def search_place_index_for_position(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchPositionRequest | PlacesV0IndexesSearchPositionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchPlaceIndexForPositionResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to
        ReverseGeocode or SearchNearby unless you require Grab data. SearchPlaceIndexForPosition is part of a previous
        Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and
        complete API (version 2). The version 2 ReverseGeocode operation gives better results in the address
        reverse-geocoding use case, while the version 2 SearchNearby operation gives better results when searching for
        businesses and points of interest near a specific location. If you are using an Amazon Web Services SDK or the
        Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under
        location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API
        version 1 when using Grab. Reverse geocodes a given coordinate and returns a legible address. Allows you to
        search for Places or points of interest near a given position.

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
            self._with_raw_response.search_place_index_for_position(
                index_name, key=key, body=body, request_options=request_options
            ),
        )

    def search_place_index_for_suggestions(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchSuggestionsRequest | PlacesV0IndexesSearchSuggestionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchPlaceIndexForSuggestionsResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Suggest
        or Autocomplete unless you require Grab data. SearchPlaceIndexForSuggestions is part of a previous Amazon
        Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete
        API (version 2). The version 2 Suggest operation gives better results for typeahead place search suggestions
        with fuzzy matching, while the version 2 Autocomplete operation gives better results for address completion
        based on partial input. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that
        the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet
        fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab.
        Generates suggestions for addresses and points of interest based on partial or misspelled free-form text. This
        operation is also known as autocomplete, autosuggest, or fuzzy matching. Optional parameters let you narrow your
        search results by bounding box or country, or bias your search toward a specific position on the globe. You can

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
            self._with_raw_response.search_place_index_for_suggestions(
                index_name, key=key, body=body, request_options=request_options
            ),
        )

    def search_text(
        self,
        *,
        key: str | None = None,
        body: V2SearchTextRequest | V2SearchTextRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchTextResponse:
        """SearchText searches for geocode and place information. You can then complete a follow-up query suggested from
        the Suggest API via a query id. For more information, see Search Text in the Amazon Location Service Developer
        Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.search_text(key=key, body=body, request_options=request_options))

    def snap_to_roads(
        self,
        *,
        key: str | None = None,
        body: V2SnapToRoadsRequest | V2SnapToRoadsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SnapToRoadsResponse:
        """SnapToRoads matches GPS trace to roads most likely traveled on. For more information, see Snap to Roads in
        the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.snap_to_roads(key=key, body=body, request_options=request_options))

    def suggest(
        self,
        *,
        key: str | None = None,
        body: V2SuggestRequest | V2SuggestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SuggestResponse:
        """Suggest provides intelligent predictions or recommendations based on the user's input or context, such as
        relevant places, points of interest, query terms or search category. It is designed to help users find places or
        point of interests candidates or identify a follow on query based on incomplete or misspelled queries. It
        returns a list of possible matches or refinements that can be used to formulate a more accurate query. Users can
        select the most appropriate suggestion and use it for further searching. The API provides options for filtering
        results by location and other attributes, and allows for additional features like phonemes and timezones. The
        response includes refined query terms and detailed place information. For more information, see Suggest in the
        Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.suggest(key=key, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_tracker_consumer(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersConsumersRequest | TrackingV0TrackersConsumersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates an association between a geofence collection and a tracker resource. This allows the tracker resource
        to communicate location data to the linked geofence collection. You can associate up to five geofence
        collections to each tracker resource. Currently not supported — Cross-account configurations, such as creating
        associations between a tracker resource in one account and a geofence collection in another account.

        Args:
            tracker_name: The name of the tracker resource to be associated with a geofence collection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_tracker_consumer(
                tracker_name, body=body, request_options=request_options
            ),
        )

    async def autocomplete(
        self,
        *,
        key: str | None = None,
        body: V2AutocompleteRequest | V2AutocompleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AutocompleteResponse:
        """Autocomplete completes potential places and addresses as the user types, based on the partial input. The API
        enhances the efficiency and accuracy of address by completing query based on a few entered keystrokes. It helps
        you by completing partial queries with valid address completion. Also, the API supports the filtering of results
        based on geographic location, country, or specific place types, and can be tailored using optional parameters
        like language and political views. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
        customers. For more information, see Autocomplete in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.autocomplete(key=key, body=body, request_options=request_options))

    async def batch_delete_device_position_history(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersDeletePositionsRequest | TrackingV0TrackersDeletePositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteDevicePositionHistoryResponse:
        """Deletes the position history of one or more devices from a tracker resource.

        Args:
            tracker_name: The name of the tracker resource to delete the device position history from.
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
            await self._with_raw_response.batch_delete_device_position_history(
                tracker_name, body=body, request_options=request_options
            ),
        )

    async def batch_delete_geofence(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsDeleteGeofencesRequest | GeofencingV0CollectionsDeleteGeofencesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteGeofenceResponse:
        """Deletes a batch of geofences from a geofence collection. This operation deletes the resource permanently.

        Args:
            collection_name: The geofence collection storing the geofences to be deleted.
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
            await self._with_raw_response.batch_delete_geofence(
                collection_name, body=body, request_options=request_options
            ),
        )

    async def batch_get_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersGetPositionsRequest | TrackingV0TrackersGetPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetDevicePositionResponse:
        """Lists the latest device positions for requested devices.

        Args:
            tracker_name: The tracker resource retrieving the device position.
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
            await self._with_raw_response.batch_get_device_position(
                tracker_name, body=body, request_options=request_options
            ),
        )

    async def batch_put_geofence(
        self,
        collection_name: str,
        *,
        body: GeofencingV0CollectionsPutGeofencesRequest | GeofencingV0CollectionsPutGeofencesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchPutGeofenceResponse:
        """A batch request for storing geofence geometries into a given geofence collection, or updates the geometry of
        an existing geofence if a geofence ID is included in the request.

        Args:
            collection_name: The geofence collection storing the geofences.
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
            await self._with_raw_response.batch_put_geofence(
                collection_name, body=body, request_options=request_options
            ),
        )

    async def calculate_isolines(
        self,
        *,
        key: str | None = None,
        body: V2IsolinesRequest | V2IsolinesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalculateIsolinesResponse:
        """Calculates areas that can be reached within specified time or distance thresholds from a given point. For
        example, you can use this operation to determine the area within a 30-minute drive of a store location, find
        neighborhoods within walking distance of a school, or identify delivery zones based on drive time. Isolines
        (also known as isochrones for time-based calculations) are useful for various applications including: Service
        area visualization - Show customers the area you can serve within promised delivery times Site selection -
        Analyze potential business locations based on population within travel distance Site selection - Determine areas
        that can be reached within specified response times Route preferences such as avoiding toll roads or ferries are
        treated as preferences rather than absolute restrictions. If a viable route cannot be calculated while honoring
        all preferences, some may be ignored. For more information, see Calculate isolines in the Amazon Location
        Service Developer Guide.

        Args:
            key: An Amazon Location Service API Key with access to this action. If omitted, the request must be signed
                using Signature Version 4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.calculate_isolines(key=key, body=body, request_options=request_options)
        )

    async def calculate_route(
        self,
        calculator_name: str,
        *,
        key: str | None = None,
        body: RoutesV0CalculatorsCalculateRouteRequest | RoutesV0CalculatorsCalculateRouteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalculateRouteResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to
        CalculateRoutes or CalculateIsolines unless you require Grab data. CalculateRoute is part of a previous Amazon
        Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete
        API (version 2). The version 2 CalculateRoutes operation gives better results for point-to-point routing, while
        the version 2 CalculateIsolines operation adds support for calculating service areas and travel time envelopes.
        If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2
        is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API
        version 2, we recommend you continue using API version 1 when using Grab. Calculates a route given the following
        required parameters: DeparturePosition and DestinationPosition. Requires that you first create a route
        calculator resource. By default, a request that doesn't specify a departure time uses the best time of day to
        travel with the best traffic conditions when calculating the route. Additional options include: Specifyi

        Args:
            calculator_name: The name of the route calculator resource that you want to use to calculate the route.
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
            await self._with_raw_response.calculate_route(
                calculator_name, key=key, body=body, request_options=request_options
            ),
        )

    async def calculate_route_matrix(
        self,
        calculator_name: str,
        *,
        key: str | None = None,
        body: (
            RoutesV0CalculatorsCalculateRouteMatrixRequest | RoutesV0CalculatorsCalculateRouteMatrixRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalculateRouteMatrixResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2
        CalculateRouteMatrix unless you require Grab data. This version of CalculateRouteMatrix is part of a previous
        Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and
        complete API (version 2). The version 2 CalculateRouteMatrix operation gives better results for matrix routing
        calculations. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes
        API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported
        in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Routes V2 API Reference or the Developer Guide. Calculates a route matrix given the following
        required parameters: DeparturePositions and DestinationPositions. CalculateRouteMatrix calculates routes and
        returns the travel time and travel distance from each departure position to each destination position in the
        request. For example, given departure positions A and B, and destination positions X and Y, Calcu

        Args:
            calculator_name: The name of the route calculator resource that you want to use to calculate the route
                matrix.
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
            await self._with_raw_response.calculate_route_matrix(
                calculator_name, key=key, body=body, request_options=request_options
            ),
        )

    async def calculate_route_matrix_amazon_location_service_operations_api(
        self,
        *,
        key: str | None = None,
        body: V2RouteMatrixRequest | V2RouteMatrixRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GeoRoutesCalculateRouteMatrixResponse:
        """Use CalculateRouteMatrix to compute results for all pairs of Origins to Destinations. Each row corresponds to
        one entry in Origins. Each entry in the row corresponds to the route from that entry in Origins to an entry in
        Destinations positions. For more information, see Calculate route matrix in the Amazon Location Service
        Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.calculate_route_matrix_amazon_location_service_operations_api(
                key=key, body=body, request_options=request_options
            ),
        )

    async def disassociate_tracker_consumer(
        self, tracker_name: str, consumer_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the association between a tracker resource and a geofence collection. Once you unlink a tracker
        resource from a geofence collection, the tracker positions will no longer be automatically evaluated against
        geofences.

        Args:
            tracker_name: The name of the tracker resource to be dissociated from the consumer.
            consumer_arn: The Amazon Resource Name (ARN) for the geofence collection to be disassociated from the
                tracker resource. Used when you need to specify a resource across all Amazon Web Services. Format
                example: arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollectionConsumer
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_tracker_consumer(
                tracker_name, consumer_arn, request_options=request_options
            ),
        )

    async def forecast_geofence_events(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsForecastGeofenceEventsRequest
            | GeofencingV0CollectionsForecastGeofenceEventsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ForecastGeofenceEventsResponse:
        """This action forecasts future geofence events that are likely to occur within a specified time horizon if a
        device continues moving at its current speed. Each forecasted event is associated with a geofence from a
        provided geofence collection. A forecast event can have one of the following states: ENTER: The device position
        is outside the referenced geofence, but the device may cross into the geofence during the forecasting time
        horizon if it maintains its current speed. EXIT: The device position is inside the referenced geofence, but the
        device may leave the geofence during the forecasted time horizon if the device maintains it's current speed.
        IDLE:The device is inside the geofence, and it will remain inside the geofence through the end of the time
        horizon if the device maintains it's current speed. Heading direction is not considered in the current version.
        The API takes a conservative approach and includes events that can occur for any heading.

        Args:
            collection_name: The name of the geofence collection.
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
            await self._with_raw_response.forecast_geofence_events(
                collection_name, body=body, request_options=request_options
            ),
        )

    async def geocode(
        self,
        *,
        key: str | None = None,
        body: V2GeocodeRequest | V2GeocodeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GeocodeResponse:
        """Geocode converts a textual address or place into geographic coordinates. You can obtain geographic
        coordinates, address component, and other related information. It supports flexible queries, including free-form
        text or structured queries with components like street names, postal codes, and regions. The Geocode API can
        also provide additional features such as time zone information and the inclusion of political views. Not
        supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more information, see Geocode
        in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.geocode(key=key, body=body, request_options=request_options))

    async def get_device_position_history(
        self,
        tracker_name: str,
        device_id: str,
        *,
        body: (
            TrackingV0TrackersDevicesListPositionsRequest | TrackingV0TrackersDevicesListPositionsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDevicePositionHistoryResponse:
        """Retrieves the device position history from a tracker resource within a specified range of time. Device
        positions are deleted after 30 days.

        Args:
            tracker_name: The tracker resource receiving the request for the device position history.
            device_id: The device whose position history you want to retrieve.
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
            await self._with_raw_response.get_device_position_history(
                tracker_name, device_id, body=body, request_options=request_options
            ),
        )

    async def get_geofence(
        self, collection_name: str, geofence_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGeofenceResponse:
        """Retrieves the geofence details from a geofence collection. The returned geometry will always match the
        geometry format used when the geofence was created.

        Args:
            collection_name: The geofence collection storing the target geofence.
            geofence_id: The geofence you're retrieving details for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_geofence(collection_name, geofence_id, request_options=request_options)
        )

    async def get_glyphs(
        self, font_stack: str, font_unicode_range: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGlyphsResponse:
        """GetGlyphs returns the map's glyphs. For more information, see Style labels with glyphs in the Amazon Location
        Service Developer Guide.

        Args:
            font_stack: Name of the FontStack to retrieve. Example: Amazon Ember Bold,Noto Sans Bold. The supported font
                stacks are as follows: Amazon Ember Bold Amazon Ember Bold Italic Amazon Ember Bold,Noto Sans Bold
                Amazon Ember Bold,Noto Sans Bold,Noto Sans Arabic Bold Amazon Ember Condensed RC BdItalic Amazon Ember
                Condensed RC Bold Amazon Ember Condensed RC Bold Italic Amazon Ember Condensed RC Bold,Noto Sans Bold
                Amazon Ember Condensed RC Bold,Noto Sans Bold,Noto Sans Arabic Condensed Bold Amazon Ember Condensed RC
                Light Amazon Ember Condensed RC Light Italic Amazon Ember Condensed RC LtItalic Amazon Ember Co
            font_unicode_range: A Unicode range of characters to download glyphs for. This must be aligned to multiples
                of 256. Example: 0-255.pbf
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_glyphs(font_stack, font_unicode_range, request_options=request_options)
        )

    async def get_map_glyphs(
        self,
        map_name: str,
        font_stack: str,
        font_unicode_range: str,
        *,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMapGlyphsResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetGlyphs
        unless you require Grab data. GetMapGlyphs is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetGlyphs
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves glyphs used to display labels on a map.

        Args:
            map_name: The map resource associated with the glyph ﬁle.
            font_stack: A comma-separated list of fonts to load glyphs from in order of preference. For example, Noto
                Sans Regular, Arial Unicode. Valid font stacks for Esri styles: VectorEsriDarkGrayCanvas – Ubuntu Medium
                Italic | Ubuntu Medium | Ubuntu Italic | Ubuntu Regular | Ubuntu Bold VectorEsriLightGrayCanvas – Ubuntu
                Italic | Ubuntu Regular | Ubuntu Light | Ubuntu Bold VectorEsriTopographic – Noto Sans Italic | Noto
                Sans Regular | Noto Sans Bold | Noto Serif Regular | Roboto Condensed Light Italic VectorEsriStreets –
                Arial Regular | Arial Italic | Arial Bold VectorEsriNavigation – Arial Regular | Arial Itali
            font_unicode_range: A Unicode range of characters to download glyphs for. Each response will contain 256
                characters. For example, 0–255 includes all characters from range U+0000 to 00FF. Must be aligned to
                multiples of 256.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_map_glyphs(
                map_name, font_stack, font_unicode_range, key=key, request_options=request_options
            ),
        )

    async def get_map_sprites(
        self,
        map_name: str,
        file_name: str,
        *,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMapSpritesResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetSprites
        unless you require Grab data. GetMapSprites is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetSprites
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves the sprite sheet corresponding to a map resource. The sprite sheet is a PNG image paired with a
        JSON document describing the offsets of individual icons that will be displayed on a rendered map.

        Args:
            map_name: The map resource associated with the sprite ﬁle.
            file_name: The name of the sprite ﬁle. Use the following ﬁle names for the sprite sheet: sprites.png
                sprites@2x.png for high pixel density displays For the JSON document containing image offsets. Use the
                following ﬁle names: sprites.json sprites@2x.json for high pixel density displays
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_map_sprites(map_name, file_name, key=key, request_options=request_options)
        )

    async def get_map_style_descriptor(
        self, map_name: str, *, key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMapStyleDescriptorResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to
        GetStyleDescriptor unless you require Grab data. GetMapStyleDescriptor is part of a previous Amazon Location
        Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version
        2). The version 2 GetStyleDescriptor operation gives a better user experience and is compatible with the
        remainder of the V2 Maps API. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is
        found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version
        2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps
        V2 API Reference or the Developer Guide. Retrieves the map style descriptor from a map resource. The style
        descriptor contains speciﬁcations on how features render on a map. For example, what data to display, what order
        to display the data in, and the style for the data. Style descriptors follow the Mapbox Style Specification.

        Args:
            map_name: The map resource to retrieve the style descriptor from.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_map_style_descriptor(map_name, key=key, request_options=request_options)
        )

    async def get_map_tile(
        self,
        map_name: str,
        z: str,
        x: str,
        y: str,
        *,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMapTileResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetTile
        unless you require Grab data. GetMapTile is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetTile
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves a vector data tile from the map resource. Map tiles are used by clients to render a map.
        they're addressed using a grid arrangement with an X coordinate, Y coordinate, and Z (zoom) level. The origin
        (0, 0) is the top left of the map. Increasing the zoom level by 1 doubles both the X and Y dimensions, so a tile
        containing data for the entire world at (0/0/0) will be split into 4 tiles at zoom 1 (1/0/0, 1/0/1, 1/1/0, 1/1

        Args:
            map_name: The map resource to retrieve the map tiles from.
            z: The zoom value for the map tile.
            x: The X axis value for the map tile.
            y: The Y axis value for the map tile.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_map_tile(map_name, z, x, y, key=key, request_options=request_options)
        )

    async def get_sprites(
        self,
        file_name: str,
        style: StyleOrStr,
        color_scheme: ColorSchemeOrStr,
        variant: VariantOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSpritesResponse:
        r"""GetSprites returns the map's sprites. For more information, see Style iconography with sprites in the Amazon
        Location Service Developer Guide.

        Args:
            file_name: Sprites API: The name of the sprite ﬁle to retrieve, following pattern sprites(@2x)?\.(png|json).
                Example: sprites.png
            style: Style specifies the desired map style for the Sprites APIs.
            color_scheme: Sets the color tone for the map sprites, such as dark and light. Example: Light Default value:
                Light Valid values for ColorScheme are case sensitive.
            variant: Optimizes map styles for specific use case or industry. You can choose allowed variant only with
                Standard map style. Example: Default Valid values for Variant are case sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_sprites(
                file_name, style, color_scheme, variant, request_options=request_options
            ),
        )

    async def get_static_map(
        self,
        file_name: str,
        height: int,
        width: int,
        *,
        bounding_box: str | None = None,
        bounded_positions: str | None = None,
        center: str | None = None,
        color_scheme: ColorSchemeVariantNzclcaOrStr | None = None,
        compact_overlay: str | None = None,
        crop_labels: bool | None = None,
        geojson_overlay: str | None = None,
        key: str | None = None,
        label_size: LabelSizeOrStr | None = None,
        lang: str | None = None,
        padding: int | None = None,
        political_view: str | None = None,
        pois: PoisOrStr | None = None,
        radius: int | None = None,
        scale_unit: ScaleUnitOrStr | None = None,
        style: StyleGetStaticMapOrStr | None = None,
        zoom: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStaticMapResponse:
        """GetStaticMap provides high-quality static map images with customizable options. You can modify the map's
        appearance and overlay additional information. It's an ideal solution for applications requiring tailored static
        map snapshots. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more
        information, see the following topics in the Amazon Location Service Developer Guide: Static maps Customize
        static maps Overlay on the static map

        Args:
            file_name: The map scaling parameter to size the image, icons, and labels. It follows the pattern of
                ^map(@2x)?$. Example: map, map@2x
            height: Specifies the height of the map image.
            width: Specifies the width of the map image.
            bounding_box: Takes in two pairs of coordinates in World Geodetic System (WGS 84) format: [longitude,
                latitude], denoting south-westerly and north-easterly edges of the image. The underlying area becomes
                the view of the image. Example: -123.17075,49.26959,-123.08125,49.31429
            bounded_positions: Takes in two or more pair of coordinates in World Geodetic System (WGS 84) format:
                [longitude, latitude], with each coordinate separated by a comma. The API will generate an image to
                encompass all of the provided coordinates. Cannot be used with Zoom and or Radius Example:
                97.170451,78.039098,99.045536,27.176178
            center: Takes in a pair of coordinates in World Geodetic System (WGS 84) format: [longitude, latitude],
                which becomes the center point of the image. This parameter requires that either zoom or radius is set.
                Cannot be used with Zoom and or Radius Example: 49.295,-123.108
            color_scheme: Sets the color tone for the map, such as dark and light. Example: Light Default value: Light
                Valid values for ColorScheme are case sensitive.
            compact_overlay: Takes in a string to draw geometries on the image. The input is a comma separated format as
                follows format: [Lon, Lat] Example:
                line:-122.407653,37.798557,-122.413291,37.802443;color=%23DD0000;width=7;outline-color=#00DD00;outline-width=5yd|point:-122.40572,37.80004;label=Fog
                Hill Market;size=large;text-color=%23DD0000;color=#EE4B2B Currently it supports the following geometry
                types: point, line and polygon. It does not support multiPoint , multiLine and multiPolgyon.
            crop_labels: It is a flag that takes in true or false. It prevents the labels that are on the edge of the
                image from being cut or obscured.
            geojson_overlay: Takes in a string to draw geometries on the image. The input is a valid GeoJSON collection
                object. Example: {"type":"FeatureCollection","features":
                [{"type":"Feature","geometry":{"type":"MultiPoint","coordinates":
                [[-90.076345,51.504107],[-0.074451,51.506892]]},"properties": {"color":"#00DD00"}}]}
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            label_size: Overrides the label size auto-calculated by FileName. Takes in one of the values - Small or
                Large.
            lang: Specifies the language on the map labels using the BCP 47 language tag, limited to ISO 639-1
                two-letter language codes. If the specified language data isn't available for the map image, the labels
                will default to the regional primary language. Supported codes: ar as az be bg bn bs ca cs cy da de el
                en es et eu fi fo fr ga gl gn gu he hi hr hu hy id is it ja ka kk km kn ko ky lt lv mk ml mr ms mt my nl
                no or pa pl pt ro ru sk sl sq sr sv ta te th tr uk uz vi zh
            padding: Applies additional space (in pixels) around overlay feature to prevent them from being cut or
                obscured. Value for max and min is determined by: Min: 1 Max: min(height, width)/4 Example: 100
            political_view: Specifies the political view, using ISO 3166-2 or ISO 3166-3 country code format. The
                following political views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice
                Field and Tierra Del Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands
                EGY: Egypt's view on Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi
                Triangle MAR: Morocco's view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the
                Halaib Triangle SRB: Serbia's view on Kosovo, Vukovar, and Sarengrad Islands SUR: Suriname's view on the
                Co
            pois: Determines if the result image will display icons representing points of interest on the map.
            radius: Used with center parameter, it specifies the zoom of the image where you can control it on a
                granular level. Takes in any value &gt;= 1. Example: 1500 Cannot be used with Zoom. Unit: Meters
            scale_unit: Displays a scale on the bottom right of the map image with the unit specified in the input.
                Example: KilometersMiles, Miles, Kilometers, MilesKilometers
            style: Style specifies the desired map style.
            zoom: Specifies the zoom level of the map image. Cannot be used with Radius.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoMapsValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_static_map(
                file_name,
                height,
                width,
                bounding_box=bounding_box,
                bounded_positions=bounded_positions,
                center=center,
                color_scheme=color_scheme,
                compact_overlay=compact_overlay,
                crop_labels=crop_labels,
                geojson_overlay=geojson_overlay,
                key=key,
                label_size=label_size,
                lang=lang,
                padding=padding,
                political_view=political_view,
                pois=pois,
                radius=radius,
                scale_unit=scale_unit,
                style=style,
                zoom=zoom,
                request_options=request_options,
            ),
        )

    async def get_style_descriptor(
        self,
        style: StyleOrStr,
        *,
        color_scheme: ColorSchemeVariantNzclcaOrStr | None = None,
        political_view: str | None = None,
        terrain: TerrainOrStr | None = None,
        contour_density: ContourDensityOrStr | None = None,
        traffic: TrafficOrStr | None = None,
        travel_modes: list[TravelModeOrStr] | None = None,
        buildings: BuildingsOrStr | None = None,
        poi_density: PoiDensityOrStr | None = None,
        poi_categories: list[PoiCategoryOrStr] | None = None,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStyleDescriptorResponse:
        """GetStyleDescriptor returns information about the style. For more information, see Style dynamic maps in the
        Amazon Location Service Developer Guide.

        Args:
            style: Style specifies the desired map style. For GrabMaps customers, ap-southeast-1 and ap-southeast-5
                regions support only the Standard and Monochrome values.
            color_scheme: Sets the color tone for the map, such as dark and light. Example: Light Default value: Light
                Valid values for ColorScheme are case sensitive.
            political_view: Specifies the political view using ISO 3166-2 or ISO 3166-3 country code format. Not
                supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. The following political
                views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice Field and Tierra Del
                Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands EGY: Egypt's view on
                Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi Triangle MAR: Morocco's
                view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the Halaib Triangle SRB: Serb
            terrain: Adjusts how physical terrain details are rendered on the map. Not supported in ap-southeast-1 and
                ap-southeast-5 regions for GrabMaps customers. The following terrain styles are currently supported:
                Hillshade: Displays the physical terrain details through shading and highlighting of elevation change
                and geographic features. Terrain3D: Displays physical terrain details and elevations as a
                three-dimensional model. Hillshade is valid only for the Standard and Monochrome map styles.
            contour_density: Displays the shape and steepness of terrain features using elevation lines. The density
                value controls how densely the available contour line information is rendered on the map. Not supported
                in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid for all map
                styles except Satellite.
            traffic: Displays real-time traffic information overlay on map, such as incident events and flow events. Not
                supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid
                for all map styles except Satellite.
            travel_modes: Renders additional map information relevant to selected travel modes. Information for multiple
                travel modes can be displayed simultaneously, although this increases the overall information density
                rendered on the map. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
                This parameter is valid for all map styles except Satellite.
            buildings: Adjusts how building details are rendered on the map. The following building styles are currently
                supported: Buildings3D: Displays buildings as three-dimensional extrusions on the map. Buildings3D is
                valid only for the Standard and Monochrome map styles.
            poi_density: Controls how densely points of interest are rendered on the map. The density value controls the
                zoom level at which each category of points of interest appears, and how quickly less prominent points
                of interest are revealed as you zoom in. Denser values display more points of interest at lower zoom
                levels. Use Off to hide all points of interest. When you omit this parameter, the map renders at Default
                density. The difference between density values is most noticeable at mid-range zoom levels. At high zoom
                levels, all density values converge on displaying every available point of interest. This
            poi_categories: Renders only the specified categories of points of interest. When you omit this parameter,
                the map renders all categories. The following categories are currently supported: FoodAndDrink
                Entertainment SightsAndMuseums Transportation Accommodations LeisureAndOutdoor Shopping
                BusinessAndServices FacilitiesAndBuildings Specify each category as a separate poi-categories query
                parameter. Duplicate values are rejected. This parameter has no effect when poi-density is set to Off,
                which hides all points of interest regardless of category. This parameter is valid only for the Standard
                and Hybrid map sty
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_style_descriptor(
                style,
                color_scheme=color_scheme,
                political_view=political_view,
                terrain=terrain,
                contour_density=contour_density,
                traffic=traffic,
                travel_modes=travel_modes,
                buildings=buildings,
                poi_density=poi_density,
                poi_categories=poi_categories,
                key=key,
                request_options=request_options,
            ),
        )

    async def get_tile(
        self,
        tileset: str,
        z: str,
        x: str,
        y: str,
        *,
        additional_features: list[AdditionalFeatureOrStr] | None = None,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTileResponse:
        """GetTile returns a tile. Map tiles are used by clients to render a map. They're addressed using a grid
        arrangement with an X coordinate, Y coordinate, and Z (zoom) level. For more information, see Tiles in the
        Amazon Location Service Developer Guide.

        Args:
            tileset: Specifies the desired tile set. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions
                support only the vector.basemap value. Valid Values: raster.satellite | vector.basemap | vector.traffic
                | raster.dem
            z: The zoom value for the map tile.
            x: The X axis value for the map tile.
            y: The Y axis value for the map tile.
            additional_features: A list of optional additional parameters such as map styles that can be requested for
                each result. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``GeoMapsValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_tile(
                tileset, z, x, y, additional_features=additional_features, key=key, request_options=request_options
            ),
        )

    async def list_device_positions(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersListPositionsRequest | TrackingV0TrackersListPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDevicePositionsResponse:
        """A batch request to retrieve all device positions.

        Args:
            tracker_name: The tracker resource containing the requested devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_device_positions(
                tracker_name, body=body, request_options=request_options
            ),
        )

    async def list_geofences(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsListGeofencesRequest | GeofencingV0CollectionsListGeofencesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGeofencesResponse:
        """Lists geofences stored in a given geofence collection.

        Args:
            collection_name: The name of the geofence collection storing the list of geofences.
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
            await self._with_raw_response.list_geofences(collection_name, body=body, request_options=request_options)
        )

    async def list_tracker_consumers(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersListConsumersRequest | TrackingV0TrackersListConsumersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTrackerConsumersResponse:
        """Lists geofence collections currently associated to the given tracker resource.

        Args:
            tracker_name: The tracker resource whose associated geofence collections you want to list.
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
            await self._with_raw_response.list_tracker_consumers(
                tracker_name, body=body, request_options=request_options
            ),
        )

    async def optimize_waypoints(
        self,
        *,
        key: str | None = None,
        body: V2OptimizeWaypointsRequest | V2OptimizeWaypointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> OptimizeWaypointsResponse:
        """OptimizeWaypoints calculates the optimal order to travel between a set of waypoints to minimize either the
        travel time or the distance travelled during the journey, based on road network restrictions and the traffic
        pattern data. For more information, see Optimize waypoints in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.optimize_waypoints(key=key, body=body, request_options=request_options)
        )

    async def put_geofence(
        self,
        collection_name: str,
        geofence_id: str,
        *,
        body: GeofencingV0CollectionsGeofencesRequest | GeofencingV0CollectionsGeofencesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutGeofenceResponse:
        """Stores a geofence geometry in a given geofence collection, or updates the geometry of an existing geofence if
        a geofence ID is included in the request.

        Args:
            collection_name: The geofence collection to store the geofence in.
            geofence_id: An identifier for the geofence. For example, ExampleGeofence-1.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_geofence(
                collection_name, geofence_id, body=body, request_options=request_options
            ),
        )

    async def reverse_geocode(
        self,
        *,
        key: str | None = None,
        body: V2ReverseGeocodeRequest | V2ReverseGeocodeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReverseGeocodeResponse:
        """ReverseGeocode converts geographic coordinates into a human-readable address or place. You can obtain address
        component, and other related information such as place type, category, street information. The Reverse Geocode
        API supports filtering to on place type so that you can refine result based on your need. Also, The Reverse
        Geocode API can also provide additional features such as time zone information and the inclusion of political
        views. For more information, see Reverse Geocode in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.reverse_geocode(key=key, body=body, request_options=request_options)
        )

    async def search_nearby(
        self,
        *,
        key: str | None = None,
        body: V2SearchNearbyRequest | V2SearchNearbyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchNearbyResponse:
        """SearchNearby queries for points of interest within a radius from a central coordinates, returning place
        results with optional filters such as categories, business chains, food types and more. The API returns details
        such as a place name, address, phone, category, food type, contact, opening hours. Also, the API can return
        phonemes, time zones and more based on requested parameters. Not supported in ap-southeast-1 and ap-southeast-5
        regions for GrabMaps customers. For more information, see Search Nearby in the Amazon Location Service Developer
        Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.search_nearby(key=key, body=body, request_options=request_options))

    async def search_place_index_for_position(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchPositionRequest | PlacesV0IndexesSearchPositionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchPlaceIndexForPositionResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to
        ReverseGeocode or SearchNearby unless you require Grab data. SearchPlaceIndexForPosition is part of a previous
        Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and
        complete API (version 2). The version 2 ReverseGeocode operation gives better results in the address
        reverse-geocoding use case, while the version 2 SearchNearby operation gives better results when searching for
        businesses and points of interest near a specific location. If you are using an Amazon Web Services SDK or the
        Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under
        location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API
        version 1 when using Grab. Reverse geocodes a given coordinate and returns a legible address. Allows you to
        search for Places or points of interest near a given position.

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
            await self._with_raw_response.search_place_index_for_position(
                index_name, key=key, body=body, request_options=request_options
            ),
        )

    async def search_place_index_for_suggestions(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchSuggestionsRequest | PlacesV0IndexesSearchSuggestionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchPlaceIndexForSuggestionsResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Suggest
        or Autocomplete unless you require Grab data. SearchPlaceIndexForSuggestions is part of a previous Amazon
        Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete
        API (version 2). The version 2 Suggest operation gives better results for typeahead place search suggestions
        with fuzzy matching, while the version 2 Autocomplete operation gives better results for address completion
        based on partial input. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that
        the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet
        fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab.
        Generates suggestions for addresses and points of interest based on partial or misspelled free-form text. This
        operation is also known as autocomplete, autosuggest, or fuzzy matching. Optional parameters let you narrow your
        search results by bounding box or country, or bias your search toward a specific position on the globe. You can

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
            await self._with_raw_response.search_place_index_for_suggestions(
                index_name, key=key, body=body, request_options=request_options
            ),
        )

    async def search_text(
        self,
        *,
        key: str | None = None,
        body: V2SearchTextRequest | V2SearchTextRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchTextResponse:
        """SearchText searches for geocode and place information. You can then complete a follow-up query suggested from
        the Suggest API via a query id. For more information, see Search Text in the Amazon Location Service Developer
        Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.search_text(key=key, body=body, request_options=request_options))

    async def snap_to_roads(
        self,
        *,
        key: str | None = None,
        body: V2SnapToRoadsRequest | V2SnapToRoadsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SnapToRoadsResponse:
        """SnapToRoads matches GPS trace to roads most likely traveled on. For more information, see Snap to Roads in
        the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoRoutesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.snap_to_roads(key=key, body=body, request_options=request_options))

    async def suggest(
        self,
        *,
        key: str | None = None,
        body: V2SuggestRequest | V2SuggestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SuggestResponse:
        """Suggest provides intelligent predictions or recommendations based on the user's input or context, such as
        relevant places, points of interest, query terms or search category. It is designed to help users find places or
        point of interests candidates or identify a follow on query based on incomplete or misspelled queries. It
        returns a list of possible matches or refinements that can be used to formulate a more accurate query. Users can
        select the most appropriate suggestion and use it for further searching. The API provides options for filtering
        results by location and other attributes, and allows for additional features like phonemes and timezones. The
        response includes refined query terms and detailed place information. For more information, see Suggest in the
        Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.suggest(key=key, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_tracker_consumer(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersConsumersRequest | TrackingV0TrackersConsumersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateTrackerConsumerErrorBody]:
        """Creates an association between a geofence collection and a tracker resource. This allows the tracker resource
        to communicate location data to the linked geofence collection. You can associate up to five geofence
        collections to each tracker resource. Currently not supported — Cross-account configurations, such as creating
        associations between a tracker resource in one account and a geofence collection in another account.

        Args:
            tracker_name: The name of the tracker resource to be associated with a geofence collection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/consumers"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersConsumersRequest | TrackingV0TrackersConsumersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_tracker_consumer_error_mapper,
            request_options=request_options,
        )

    def autocomplete(
        self,
        *,
        key: str | None = None,
        body: V2AutocompleteRequest | V2AutocompleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AutocompleteResponse, AutocompleteErrorBody]:
        """Autocomplete completes potential places and addresses as the user types, based on the partial input. The API
        enhances the efficiency and accuracy of address by completing query based on a few entered keystrokes. It helps
        you by completing partial queries with valid address completion. Also, the API supports the filtering of results
        based on geographic location, country, or specific place types, and can be tailored using optional parameters
        like language and political views. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
        customers. For more information, see Autocomplete in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/autocomplete"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2AutocompleteRequest | V2AutocompleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AutocompleteResponse],
            error_mapper=autocomplete_error_mapper,
            request_options=request_options,
        )

    def batch_delete_device_position_history(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersDeletePositionsRequest | TrackingV0TrackersDeletePositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteDevicePositionHistoryResponse, BatchDeleteDevicePositionHistoryErrorBody]:
        """Deletes the position history of one or more devices from a tracker resource.

        Args:
            tracker_name: The name of the tracker resource to delete the device position history from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/delete-positions"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TrackingV0TrackersDeletePositionsRequest | TrackingV0TrackersDeletePositionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteDevicePositionHistoryResponse],
            error_mapper=batch_delete_device_position_history_error_mapper,
            request_options=request_options,
        )

    def batch_delete_geofence(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsDeleteGeofencesRequest | GeofencingV0CollectionsDeleteGeofencesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteGeofenceResponse, BatchDeleteGeofenceErrorBody]:
        """Deletes a batch of geofences from a geofence collection. This operation deletes the resource permanently.

        Args:
            collection_name: The geofence collection storing the geofences to be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/delete-geofences"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsDeleteGeofencesRequest | GeofencingV0CollectionsDeleteGeofencesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteGeofenceResponse],
            error_mapper=batch_delete_geofence_error_mapper,
            request_options=request_options,
        )

    def batch_get_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersGetPositionsRequest | TrackingV0TrackersGetPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetDevicePositionResponse, BatchGetDevicePositionErrorBody]:
        """Lists the latest device positions for requested devices.

        Args:
            tracker_name: The tracker resource retrieving the device position.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/get-positions"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersGetPositionsRequest | TrackingV0TrackersGetPositionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetDevicePositionResponse],
            error_mapper=batch_get_device_position_error_mapper,
            request_options=request_options,
        )

    def batch_put_geofence(
        self,
        collection_name: str,
        *,
        body: GeofencingV0CollectionsPutGeofencesRequest | GeofencingV0CollectionsPutGeofencesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutGeofenceResponse, BatchPutGeofenceErrorBody]:
        """A batch request for storing geofence geometries into a given geofence collection, or updates the geometry of
        an existing geofence if a geofence ID is included in the request.

        Args:
            collection_name: The geofence collection storing the geofences.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/put-geofences"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsPutGeofencesRequest | GeofencingV0CollectionsPutGeofencesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchPutGeofenceResponse],
            error_mapper=batch_put_geofence_error_mapper,
            request_options=request_options,
        )

    def calculate_isolines(
        self,
        *,
        key: str | None = None,
        body: V2IsolinesRequest | V2IsolinesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalculateIsolinesResponse, CalculateIsolinesErrorBody]:
        """Calculates areas that can be reached within specified time or distance thresholds from a given point. For
        example, you can use this operation to determine the area within a 30-minute drive of a store location, find
        neighborhoods within walking distance of a school, or identify delivery zones based on drive time. Isolines
        (also known as isochrones for time-based calculations) are useful for various applications including: Service
        area visualization - Show customers the area you can serve within promised delivery times Site selection -
        Analyze potential business locations based on population within travel distance Site selection - Determine areas
        that can be reached within specified response times Route preferences such as avoiding toll roads or ferries are
        treated as preferences rather than absolute restrictions. If a viable route cannot be calculated while honoring
        all preferences, some may be ignored. For more information, see Calculate isolines in the Amazon Location
        Service Developer Guide.

        Args:
            key: An Amazon Location Service API Key with access to this action. If omitted, the request must be signed
                using Signature Version 4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/isolines"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2IsolinesRequest | V2IsolinesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CalculateIsolinesResponse],
            error_mapper=calculate_isolines_error_mapper,
            request_options=request_options,
        )

    def calculate_route(
        self,
        calculator_name: str,
        *,
        key: str | None = None,
        body: RoutesV0CalculatorsCalculateRouteRequest | RoutesV0CalculatorsCalculateRouteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalculateRouteResponse, CalculateRouteErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to
        CalculateRoutes or CalculateIsolines unless you require Grab data. CalculateRoute is part of a previous Amazon
        Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete
        API (version 2). The version 2 CalculateRoutes operation gives better results for point-to-point routing, while
        the version 2 CalculateIsolines operation adds support for calculating service areas and travel time envelopes.
        If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2
        is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API
        version 2, we recommend you continue using API version 1 when using Grab. Calculates a route given the following
        required parameters: DeparturePosition and DestinationPosition. Requires that you first create a route
        calculator resource. By default, a request that doesn't specify a departure time uses the best time of day to
        travel with the best traffic conditions when calculating the route. Additional options include: Specifyi

        Args:
            calculator_name: The name of the route calculator resource that you want to use to calculate the route.
            key: The optional API key to authorize the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}/calculate/route"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RoutesV0CalculatorsCalculateRouteRequest | RoutesV0CalculatorsCalculateRouteRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CalculateRouteResponse],
            error_mapper=calculate_route_error_mapper,
            request_options=request_options,
        )

    def calculate_route_matrix(
        self,
        calculator_name: str,
        *,
        key: str | None = None,
        body: (
            RoutesV0CalculatorsCalculateRouteMatrixRequest | RoutesV0CalculatorsCalculateRouteMatrixRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalculateRouteMatrixResponse, CalculateRouteMatrixErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2
        CalculateRouteMatrix unless you require Grab data. This version of CalculateRouteMatrix is part of a previous
        Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and
        complete API (version 2). The version 2 CalculateRouteMatrix operation gives better results for matrix routing
        calculations. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes
        API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported
        in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Routes V2 API Reference or the Developer Guide. Calculates a route matrix given the following
        required parameters: DeparturePositions and DestinationPositions. CalculateRouteMatrix calculates routes and
        returns the travel time and travel distance from each departure position to each destination position in the
        request. For example, given departure positions A and B, and destination positions X and Y, Calcu

        Args:
            calculator_name: The name of the route calculator resource that you want to use to calculate the route
                matrix.
            key: The optional API key to authorize the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}/calculate/route-matrix"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RoutesV0CalculatorsCalculateRouteMatrixRequest
                    | RoutesV0CalculatorsCalculateRouteMatrixRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CalculateRouteMatrixResponse],
            error_mapper=calculate_route_matrix_error_mapper,
            request_options=request_options,
        )

    def calculate_route_matrix_amazon_location_service_operations_api(
        self,
        *,
        key: str | None = None,
        body: V2RouteMatrixRequest | V2RouteMatrixRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        GeoRoutesCalculateRouteMatrixResponse, CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody
    ]:
        """Use CalculateRouteMatrix to compute results for all pairs of Origins to Destinations. Each row corresponds to
        one entry in Origins. Each entry in the row corresponds to the route from that entry in Origins to an entry in
        Destinations positions. For more information, see Calculate route matrix in the Amazon Location Service
        Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/route-matrix"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2RouteMatrixRequest | V2RouteMatrixRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GeoRoutesCalculateRouteMatrixResponse],
            error_mapper=calculate_route_matrix_amazon_location_service_operations_api_error_mapper,
            request_options=request_options,
        )

    def disassociate_tracker_consumer(
        self, tracker_name: str, consumer_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateTrackerConsumerErrorBody]:
        """Removes the association between a tracker resource and a geofence collection. Once you unlink a tracker
        resource from a geofence collection, the tracker positions will no longer be automatically evaluated against
        geofences.

        Args:
            tracker_name: The name of the tracker resource to be dissociated from the consumer.
            consumer_arn: The Amazon Resource Name (ARN) for the geofence collection to be disassociated from the
                tracker resource. Used when you need to specify a resource across all Amazon Web Services. Format
                example: arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollectionConsumer
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/consumers/{ConsumerArn}"),
            path_params=[param[str]("TrackerName", tracker_name), param[str]("ConsumerArn", consumer_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_tracker_consumer_error_mapper,
            request_options=request_options,
        )

    def forecast_geofence_events(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsForecastGeofenceEventsRequest
            | GeofencingV0CollectionsForecastGeofenceEventsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ForecastGeofenceEventsResponse, ForecastGeofenceEventsErrorBody]:
        """This action forecasts future geofence events that are likely to occur within a specified time horizon if a
        device continues moving at its current speed. Each forecasted event is associated with a geofence from a
        provided geofence collection. A forecast event can have one of the following states: ENTER: The device position
        is outside the referenced geofence, but the device may cross into the geofence during the forecasting time
        horizon if it maintains its current speed. EXIT: The device position is inside the referenced geofence, but the
        device may leave the geofence during the forecasted time horizon if the device maintains it's current speed.
        IDLE:The device is inside the geofence, and it will remain inside the geofence through the end of the time
        horizon if the device maintains it's current speed. Heading direction is not considered in the current version.
        The API takes a conservative approach and includes events that can occur for any heading.

        Args:
            collection_name: The name of the geofence collection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/forecast-geofence-events"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GeofencingV0CollectionsForecastGeofenceEventsRequest
                    | GeofencingV0CollectionsForecastGeofenceEventsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ForecastGeofenceEventsResponse],
            error_mapper=forecast_geofence_events_error_mapper,
            request_options=request_options,
        )

    def geocode(
        self,
        *,
        key: str | None = None,
        body: V2GeocodeRequest | V2GeocodeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GeocodeResponse, GeocodeErrorBody]:
        """Geocode converts a textual address or place into geographic coordinates. You can obtain geographic
        coordinates, address component, and other related information. It supports flexible queries, including free-form
        text or structured queries with components like street names, postal codes, and regions. The Geocode API can
        also provide additional features such as time zone information and the inclusion of political views. Not
        supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more information, see Geocode
        in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/geocode"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2GeocodeRequest | V2GeocodeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GeocodeResponse],
            error_mapper=geocode_error_mapper,
            request_options=request_options,
        )

    def get_device_position_history(
        self,
        tracker_name: str,
        device_id: str,
        *,
        body: (
            TrackingV0TrackersDevicesListPositionsRequest | TrackingV0TrackersDevicesListPositionsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDevicePositionHistoryResponse, GetDevicePositionHistoryErrorBody]:
        """Retrieves the device position history from a tracker resource within a specified range of time. Device
        positions are deleted after 30 days.

        Args:
            tracker_name: The tracker resource receiving the request for the device position history.
            device_id: The device whose position history you want to retrieve.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/devices/{DeviceId}/list-positions"),
            path_params=[param[str]("TrackerName", tracker_name), param[str]("DeviceId", device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TrackingV0TrackersDevicesListPositionsRequest | TrackingV0TrackersDevicesListPositionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDevicePositionHistoryResponse],
            error_mapper=get_device_position_history_error_mapper,
            request_options=request_options,
        )

    def get_geofence(
        self, collection_name: str, geofence_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGeofenceResponse, GetGeofenceErrorBody]:
        """Retrieves the geofence details from a geofence collection. The returned geometry will always match the
        geometry format used when the geofence was created.

        Args:
            collection_name: The geofence collection storing the target geofence.
            geofence_id: The geofence you're retrieving details for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/geofences/{GeofenceId}"),
            path_params=[param[str]("CollectionName", collection_name), param[str]("GeofenceId", geofence_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGeofenceResponse],
            error_mapper=get_geofence_error_mapper,
            request_options=request_options,
        )

    def get_glyphs(
        self, font_stack: str, font_unicode_range: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGlyphsResponse, RawError]:
        """GetGlyphs returns the map's glyphs. For more information, see Style labels with glyphs in the Amazon Location
        Service Developer Guide.

        Args:
            font_stack: Name of the FontStack to retrieve. Example: Amazon Ember Bold,Noto Sans Bold. The supported font
                stacks are as follows: Amazon Ember Bold Amazon Ember Bold Italic Amazon Ember Bold,Noto Sans Bold
                Amazon Ember Bold,Noto Sans Bold,Noto Sans Arabic Bold Amazon Ember Condensed RC BdItalic Amazon Ember
                Condensed RC Bold Amazon Ember Condensed RC Bold Italic Amazon Ember Condensed RC Bold,Noto Sans Bold
                Amazon Ember Condensed RC Bold,Noto Sans Bold,Noto Sans Arabic Condensed Bold Amazon Ember Condensed RC
                Light Amazon Ember Condensed RC Light Italic Amazon Ember Condensed RC LtItalic Amazon Ember Co
            font_unicode_range: A Unicode range of characters to download glyphs for. This must be aligned to multiples
                of 256. Example: 0-255.pbf
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/glyphs/{FontStack}/{FontUnicodeRange}"),
            path_params=[param[str]("FontStack", font_stack), param[str]("FontUnicodeRange", font_unicode_range)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGlyphsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_map_glyphs(
        self,
        map_name: str,
        font_stack: str,
        font_unicode_range: str,
        *,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMapGlyphsResponse, GetMapGlyphsErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetGlyphs
        unless you require Grab data. GetMapGlyphs is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetGlyphs
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves glyphs used to display labels on a map.

        Args:
            map_name: The map resource associated with the glyph ﬁle.
            font_stack: A comma-separated list of fonts to load glyphs from in order of preference. For example, Noto
                Sans Regular, Arial Unicode. Valid font stacks for Esri styles: VectorEsriDarkGrayCanvas – Ubuntu Medium
                Italic | Ubuntu Medium | Ubuntu Italic | Ubuntu Regular | Ubuntu Bold VectorEsriLightGrayCanvas – Ubuntu
                Italic | Ubuntu Regular | Ubuntu Light | Ubuntu Bold VectorEsriTopographic – Noto Sans Italic | Noto
                Sans Regular | Noto Sans Bold | Noto Serif Regular | Roboto Condensed Light Italic VectorEsriStreets –
                Arial Regular | Arial Italic | Arial Bold VectorEsriNavigation – Arial Regular | Arial Itali
            font_unicode_range: A Unicode range of characters to download glyphs for. Each response will contain 256
                characters. For example, 0–255 includes all characters from range U+0000 to 00FF. Must be aligned to
                multiples of 256.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}/glyphs/{FontStack}/{FontUnicodeRange}"),
            path_params=[
                param[str]("MapName", map_name),
                param[str]("FontStack", font_stack),
                param[str]("FontUnicodeRange", font_unicode_range),
            ],
            query_params=[param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMapGlyphsResponse],
            error_mapper=get_map_glyphs_error_mapper,
            request_options=request_options,
        )

    def get_map_sprites(
        self,
        map_name: str,
        file_name: str,
        *,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMapSpritesResponse, GetMapSpritesErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetSprites
        unless you require Grab data. GetMapSprites is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetSprites
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves the sprite sheet corresponding to a map resource. The sprite sheet is a PNG image paired with a
        JSON document describing the offsets of individual icons that will be displayed on a rendered map.

        Args:
            map_name: The map resource associated with the sprite ﬁle.
            file_name: The name of the sprite ﬁle. Use the following ﬁle names for the sprite sheet: sprites.png
                sprites@2x.png for high pixel density displays For the JSON document containing image offsets. Use the
                following ﬁle names: sprites.json sprites@2x.json for high pixel density displays
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}/sprites/{FileName}"),
            path_params=[param[str]("MapName", map_name), param[str]("FileName", file_name)],
            query_params=[param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMapSpritesResponse],
            error_mapper=get_map_sprites_error_mapper,
            request_options=request_options,
        )

    def get_map_style_descriptor(
        self, map_name: str, *, key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMapStyleDescriptorResponse, GetMapStyleDescriptorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to
        GetStyleDescriptor unless you require Grab data. GetMapStyleDescriptor is part of a previous Amazon Location
        Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version
        2). The version 2 GetStyleDescriptor operation gives a better user experience and is compatible with the
        remainder of the V2 Maps API. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is
        found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version
        2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps
        V2 API Reference or the Developer Guide. Retrieves the map style descriptor from a map resource. The style
        descriptor contains speciﬁcations on how features render on a map. For example, what data to display, what order
        to display the data in, and the style for the data. Style descriptors follow the Mapbox Style Specification.

        Args:
            map_name: The map resource to retrieve the style descriptor from.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}/style-descriptor"),
            path_params=[param[str]("MapName", map_name)],
            query_params=[param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMapStyleDescriptorResponse],
            error_mapper=get_map_style_descriptor_error_mapper,
            request_options=request_options,
        )

    def get_map_tile(
        self,
        map_name: str,
        z: str,
        x: str,
        y: str,
        *,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMapTileResponse, GetMapTileErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetTile
        unless you require Grab data. GetMapTile is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetTile
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves a vector data tile from the map resource. Map tiles are used by clients to render a map.
        they're addressed using a grid arrangement with an X coordinate, Y coordinate, and Z (zoom) level. The origin
        (0, 0) is the top left of the map. Increasing the zoom level by 1 doubles both the X and Y dimensions, so a tile
        containing data for the entire world at (0/0/0) will be split into 4 tiles at zoom 1 (1/0/0, 1/0/1, 1/1/0, 1/1

        Args:
            map_name: The map resource to retrieve the map tiles from.
            z: The zoom value for the map tile.
            x: The X axis value for the map tile.
            y: The Y axis value for the map tile.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}/tiles/{Z}/{X}/{Y}"),
            path_params=[param[str]("MapName", map_name), param[str]("Z", z), param[str]("X", x), param[str]("Y", y)],
            query_params=[param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMapTileResponse],
            error_mapper=get_map_tile_error_mapper,
            request_options=request_options,
        )

    def get_sprites(
        self,
        file_name: str,
        style: StyleOrStr,
        color_scheme: ColorSchemeOrStr,
        variant: VariantOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSpritesResponse, RawError]:
        r"""GetSprites returns the map's sprites. For more information, see Style iconography with sprites in the Amazon
        Location Service Developer Guide.

        Args:
            file_name: Sprites API: The name of the sprite ﬁle to retrieve, following pattern sprites(@2x)?\.(png|json).
                Example: sprites.png
            style: Style specifies the desired map style for the Sprites APIs.
            color_scheme: Sets the color tone for the map sprites, such as dark and light. Example: Light Default value:
                Light Valid values for ColorScheme are case sensitive.
            variant: Optimizes map styles for specific use case or industry. You can choose allowed variant only with
                Standard map style. Example: Default Valid values for Variant are case sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/styles/{Style}/{ColorScheme}/{Variant}/sprites/{FileName}"),
            path_params=[
                param[str]("FileName", file_name),
                param[StyleOrStr]("Style", style),
                param[ColorSchemeOrStr]("ColorScheme", color_scheme),
                param[VariantOrStr]("Variant", variant),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSpritesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_static_map(
        self,
        file_name: str,
        height: int,
        width: int,
        *,
        bounding_box: str | None = None,
        bounded_positions: str | None = None,
        center: str | None = None,
        color_scheme: ColorSchemeVariantNzclcaOrStr | None = None,
        compact_overlay: str | None = None,
        crop_labels: bool | None = None,
        geojson_overlay: str | None = None,
        key: str | None = None,
        label_size: LabelSizeOrStr | None = None,
        lang: str | None = None,
        padding: int | None = None,
        political_view: str | None = None,
        pois: PoisOrStr | None = None,
        radius: int | None = None,
        scale_unit: ScaleUnitOrStr | None = None,
        style: StyleGetStaticMapOrStr | None = None,
        zoom: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStaticMapResponse, GetStaticMapErrorBody]:
        """GetStaticMap provides high-quality static map images with customizable options. You can modify the map's
        appearance and overlay additional information. It's an ideal solution for applications requiring tailored static
        map snapshots. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more
        information, see the following topics in the Amazon Location Service Developer Guide: Static maps Customize
        static maps Overlay on the static map

        Args:
            file_name: The map scaling parameter to size the image, icons, and labels. It follows the pattern of
                ^map(@2x)?$. Example: map, map@2x
            height: Specifies the height of the map image.
            width: Specifies the width of the map image.
            bounding_box: Takes in two pairs of coordinates in World Geodetic System (WGS 84) format: [longitude,
                latitude], denoting south-westerly and north-easterly edges of the image. The underlying area becomes
                the view of the image. Example: -123.17075,49.26959,-123.08125,49.31429
            bounded_positions: Takes in two or more pair of coordinates in World Geodetic System (WGS 84) format:
                [longitude, latitude], with each coordinate separated by a comma. The API will generate an image to
                encompass all of the provided coordinates. Cannot be used with Zoom and or Radius Example:
                97.170451,78.039098,99.045536,27.176178
            center: Takes in a pair of coordinates in World Geodetic System (WGS 84) format: [longitude, latitude],
                which becomes the center point of the image. This parameter requires that either zoom or radius is set.
                Cannot be used with Zoom and or Radius Example: 49.295,-123.108
            color_scheme: Sets the color tone for the map, such as dark and light. Example: Light Default value: Light
                Valid values for ColorScheme are case sensitive.
            compact_overlay: Takes in a string to draw geometries on the image. The input is a comma separated format as
                follows format: [Lon, Lat] Example:
                line:-122.407653,37.798557,-122.413291,37.802443;color=%23DD0000;width=7;outline-color=#00DD00;outline-width=5yd|point:-122.40572,37.80004;label=Fog
                Hill Market;size=large;text-color=%23DD0000;color=#EE4B2B Currently it supports the following geometry
                types: point, line and polygon. It does not support multiPoint , multiLine and multiPolgyon.
            crop_labels: It is a flag that takes in true or false. It prevents the labels that are on the edge of the
                image from being cut or obscured.
            geojson_overlay: Takes in a string to draw geometries on the image. The input is a valid GeoJSON collection
                object. Example: {"type":"FeatureCollection","features":
                [{"type":"Feature","geometry":{"type":"MultiPoint","coordinates":
                [[-90.076345,51.504107],[-0.074451,51.506892]]},"properties": {"color":"#00DD00"}}]}
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            label_size: Overrides the label size auto-calculated by FileName. Takes in one of the values - Small or
                Large.
            lang: Specifies the language on the map labels using the BCP 47 language tag, limited to ISO 639-1
                two-letter language codes. If the specified language data isn't available for the map image, the labels
                will default to the regional primary language. Supported codes: ar as az be bg bn bs ca cs cy da de el
                en es et eu fi fo fr ga gl gn gu he hi hr hu hy id is it ja ka kk km kn ko ky lt lv mk ml mr ms mt my nl
                no or pa pl pt ro ru sk sl sq sr sv ta te th tr uk uz vi zh
            padding: Applies additional space (in pixels) around overlay feature to prevent them from being cut or
                obscured. Value for max and min is determined by: Min: 1 Max: min(height, width)/4 Example: 100
            political_view: Specifies the political view, using ISO 3166-2 or ISO 3166-3 country code format. The
                following political views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice
                Field and Tierra Del Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands
                EGY: Egypt's view on Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi
                Triangle MAR: Morocco's view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the
                Halaib Triangle SRB: Serbia's view on Kosovo, Vukovar, and Sarengrad Islands SUR: Suriname's view on the
                Co
            pois: Determines if the result image will display icons representing points of interest on the map.
            radius: Used with center parameter, it specifies the zoom of the image where you can control it on a
                granular level. Takes in any value &gt;= 1. Example: 1500 Cannot be used with Zoom. Unit: Meters
            scale_unit: Displays a scale on the bottom right of the map image with the unit specified in the input.
                Example: KilometersMiles, Miles, Kilometers, MilesKilometers
            style: Style specifies the desired map style.
            zoom: Specifies the zoom level of the map image. Cannot be used with Radius.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/static/{FileName}"),
            path_params=[param[str]("FileName", file_name)],
            query_params=[
                param[int]("height", height),
                param[int]("width", width),
                param[str | None]("bounding-box", bounding_box),
                param[str | None]("bounded-positions", bounded_positions),
                param[str | None]("center", center),
                param[ColorSchemeVariantNzclcaOrStr | None]("color-scheme", color_scheme),
                param[str | None]("compact-overlay", compact_overlay),
                param[bool | None]("crop-labels", crop_labels),
                param[str | None]("geojson-overlay", geojson_overlay),
                param[str | None]("key", key),
                param[LabelSizeOrStr | None]("label-size", label_size),
                param[str | None]("lang", lang),
                param[int | None]("padding", padding),
                param[str | None]("political-view", political_view),
                param[PoisOrStr | None]("pois", pois),
                param[int | None]("radius", radius),
                param[ScaleUnitOrStr | None]("scale-unit", scale_unit),
                param[StyleGetStaticMapOrStr | None]("style", style),
                param[float | None]("zoom", zoom),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStaticMapResponse],
            error_mapper=get_static_map_error_mapper,
            request_options=request_options,
        )

    def get_style_descriptor(
        self,
        style: StyleOrStr,
        *,
        color_scheme: ColorSchemeVariantNzclcaOrStr | None = None,
        political_view: str | None = None,
        terrain: TerrainOrStr | None = None,
        contour_density: ContourDensityOrStr | None = None,
        traffic: TrafficOrStr | None = None,
        travel_modes: list[TravelModeOrStr] | None = None,
        buildings: BuildingsOrStr | None = None,
        poi_density: PoiDensityOrStr | None = None,
        poi_categories: list[PoiCategoryOrStr] | None = None,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStyleDescriptorResponse, RawError]:
        """GetStyleDescriptor returns information about the style. For more information, see Style dynamic maps in the
        Amazon Location Service Developer Guide.

        Args:
            style: Style specifies the desired map style. For GrabMaps customers, ap-southeast-1 and ap-southeast-5
                regions support only the Standard and Monochrome values.
            color_scheme: Sets the color tone for the map, such as dark and light. Example: Light Default value: Light
                Valid values for ColorScheme are case sensitive.
            political_view: Specifies the political view using ISO 3166-2 or ISO 3166-3 country code format. Not
                supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. The following political
                views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice Field and Tierra Del
                Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands EGY: Egypt's view on
                Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi Triangle MAR: Morocco's
                view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the Halaib Triangle SRB: Serb
            terrain: Adjusts how physical terrain details are rendered on the map. Not supported in ap-southeast-1 and
                ap-southeast-5 regions for GrabMaps customers. The following terrain styles are currently supported:
                Hillshade: Displays the physical terrain details through shading and highlighting of elevation change
                and geographic features. Terrain3D: Displays physical terrain details and elevations as a
                three-dimensional model. Hillshade is valid only for the Standard and Monochrome map styles.
            contour_density: Displays the shape and steepness of terrain features using elevation lines. The density
                value controls how densely the available contour line information is rendered on the map. Not supported
                in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid for all map
                styles except Satellite.
            traffic: Displays real-time traffic information overlay on map, such as incident events and flow events. Not
                supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid
                for all map styles except Satellite.
            travel_modes: Renders additional map information relevant to selected travel modes. Information for multiple
                travel modes can be displayed simultaneously, although this increases the overall information density
                rendered on the map. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
                This parameter is valid for all map styles except Satellite.
            buildings: Adjusts how building details are rendered on the map. The following building styles are currently
                supported: Buildings3D: Displays buildings as three-dimensional extrusions on the map. Buildings3D is
                valid only for the Standard and Monochrome map styles.
            poi_density: Controls how densely points of interest are rendered on the map. The density value controls the
                zoom level at which each category of points of interest appears, and how quickly less prominent points
                of interest are revealed as you zoom in. Denser values display more points of interest at lower zoom
                levels. Use Off to hide all points of interest. When you omit this parameter, the map renders at Default
                density. The difference between density values is most noticeable at mid-range zoom levels. At high zoom
                levels, all density values converge on displaying every available point of interest. This
            poi_categories: Renders only the specified categories of points of interest. When you omit this parameter,
                the map renders all categories. The following categories are currently supported: FoodAndDrink
                Entertainment SightsAndMuseums Transportation Accommodations LeisureAndOutdoor Shopping
                BusinessAndServices FacilitiesAndBuildings Specify each category as a separate poi-categories query
                parameter. Duplicate values are rejected. This parameter has no effect when poi-density is set to Off,
                which hides all points of interest regardless of category. This parameter is valid only for the Standard
                and Hybrid map sty
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/styles/{Style}/descriptor"),
            path_params=[param[StyleOrStr]("Style", style)],
            query_params=[
                param[ColorSchemeVariantNzclcaOrStr | None]("color-scheme", color_scheme),
                param[str | None]("political-view", political_view),
                param[TerrainOrStr | None]("terrain", terrain),
                param[ContourDensityOrStr | None]("contour-density", contour_density),
                param[TrafficOrStr | None]("traffic", traffic),
                param[list[TravelModeOrStr] | None]("travel-modes", travel_modes),
                param[BuildingsOrStr | None]("buildings", buildings),
                param[PoiDensityOrStr | None]("poi-density", poi_density),
                param[list[PoiCategoryOrStr] | None]("poi-categories", poi_categories),
                param[str | None]("key", key),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStyleDescriptorResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_tile(
        self,
        tileset: str,
        z: str,
        x: str,
        y: str,
        *,
        additional_features: list[AdditionalFeatureOrStr] | None = None,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTileResponse, GetTileErrorBody]:
        """GetTile returns a tile. Map tiles are used by clients to render a map. They're addressed using a grid
        arrangement with an X coordinate, Y coordinate, and Z (zoom) level. For more information, see Tiles in the
        Amazon Location Service Developer Guide.

        Args:
            tileset: Specifies the desired tile set. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions
                support only the vector.basemap value. Valid Values: raster.satellite | vector.basemap | vector.traffic
                | raster.dem
            z: The zoom value for the map tile.
            x: The X axis value for the map tile.
            y: The Y axis value for the map tile.
            additional_features: A list of optional additional parameters such as map styles that can be requested for
                each result. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/tiles/{Tileset}/{Z}/{X}/{Y}"),
            path_params=[param[str]("Tileset", tileset), param[str]("Z", z), param[str]("X", x), param[str]("Y", y)],
            query_params=[
                param[list[AdditionalFeatureOrStr] | None]("additional-features", additional_features),
                param[str | None]("key", key),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTileResponse],
            error_mapper=get_tile_error_mapper,
            request_options=request_options,
        )

    def list_device_positions(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersListPositionsRequest | TrackingV0TrackersListPositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevicePositionsResponse, ListDevicePositionsErrorBody]:
        """A batch request to retrieve all device positions.

        Args:
            tracker_name: The tracker resource containing the requested devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/list-positions"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersListPositionsRequest | TrackingV0TrackersListPositionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDevicePositionsResponse],
            error_mapper=list_device_positions_error_mapper,
            request_options=request_options,
        )

    def list_geofences(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsListGeofencesRequest | GeofencingV0CollectionsListGeofencesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGeofencesResponse, ListGeofencesErrorBody]:
        """Lists geofences stored in a given geofence collection.

        Args:
            collection_name: The name of the geofence collection storing the list of geofences.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/list-geofences"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsListGeofencesRequest | GeofencingV0CollectionsListGeofencesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGeofencesResponse],
            error_mapper=list_geofences_error_mapper,
            request_options=request_options,
        )

    def list_tracker_consumers(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersListConsumersRequest | TrackingV0TrackersListConsumersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrackerConsumersResponse, ListTrackerConsumersErrorBody]:
        """Lists geofence collections currently associated to the given tracker resource.

        Args:
            tracker_name: The tracker resource whose associated geofence collections you want to list.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/list-consumers"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersListConsumersRequest | TrackingV0TrackersListConsumersRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTrackerConsumersResponse],
            error_mapper=list_tracker_consumers_error_mapper,
            request_options=request_options,
        )

    def optimize_waypoints(
        self,
        *,
        key: str | None = None,
        body: V2OptimizeWaypointsRequest | V2OptimizeWaypointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[OptimizeWaypointsResponse, OptimizeWaypointsErrorBody]:
        """OptimizeWaypoints calculates the optimal order to travel between a set of waypoints to minimize either the
        travel time or the distance travelled during the journey, based on road network restrictions and the traffic
        pattern data. For more information, see Optimize waypoints in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/optimize-waypoints"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2OptimizeWaypointsRequest | V2OptimizeWaypointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[OptimizeWaypointsResponse],
            error_mapper=optimize_waypoints_error_mapper,
            request_options=request_options,
        )

    def put_geofence(
        self,
        collection_name: str,
        geofence_id: str,
        *,
        body: GeofencingV0CollectionsGeofencesRequest | GeofencingV0CollectionsGeofencesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutGeofenceResponse, PutGeofenceErrorBody]:
        """Stores a geofence geometry in a given geofence collection, or updates the geometry of an existing geofence if
        a geofence ID is included in the request.

        Args:
            collection_name: The geofence collection to store the geofence in.
            geofence_id: An identifier for the geofence. For example, ExampleGeofence-1.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/geofences/{GeofenceId}"),
            path_params=[param[str]("CollectionName", collection_name), param[str]("GeofenceId", geofence_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsGeofencesRequest | GeofencingV0CollectionsGeofencesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutGeofenceResponse],
            error_mapper=put_geofence_error_mapper,
            request_options=request_options,
        )

    def reverse_geocode(
        self,
        *,
        key: str | None = None,
        body: V2ReverseGeocodeRequest | V2ReverseGeocodeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReverseGeocodeResponse, ReverseGeocodeErrorBody]:
        """ReverseGeocode converts geographic coordinates into a human-readable address or place. You can obtain address
        component, and other related information such as place type, category, street information. The Reverse Geocode
        API supports filtering to on place type so that you can refine result based on your need. Also, The Reverse
        Geocode API can also provide additional features such as time zone information and the inclusion of political
        views. For more information, see Reverse Geocode in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/reverse-geocode"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ReverseGeocodeRequest | V2ReverseGeocodeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReverseGeocodeResponse],
            error_mapper=reverse_geocode_error_mapper,
            request_options=request_options,
        )

    def search_nearby(
        self,
        *,
        key: str | None = None,
        body: V2SearchNearbyRequest | V2SearchNearbyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchNearbyResponse, SearchNearbyErrorBody]:
        """SearchNearby queries for points of interest within a radius from a central coordinates, returning place
        results with optional filters such as categories, business chains, food types and more. The API returns details
        such as a place name, address, phone, category, food type, contact, opening hours. Also, the API can return
        phonemes, time zones and more based on requested parameters. Not supported in ap-southeast-1 and ap-southeast-5
        regions for GrabMaps customers. For more information, see Search Nearby in the Amazon Location Service Developer
        Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/search-nearby"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2SearchNearbyRequest | V2SearchNearbyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchNearbyResponse],
            error_mapper=search_nearby_error_mapper,
            request_options=request_options,
        )

    def search_place_index_for_position(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchPositionRequest | PlacesV0IndexesSearchPositionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchPlaceIndexForPositionResponse, SearchPlaceIndexForPositionErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to
        ReverseGeocode or SearchNearby unless you require Grab data. SearchPlaceIndexForPosition is part of a previous
        Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and
        complete API (version 2). The version 2 ReverseGeocode operation gives better results in the address
        reverse-geocoding use case, while the version 2 SearchNearby operation gives better results when searching for
        businesses and points of interest near a specific location. If you are using an Amazon Web Services SDK or the
        Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under
        location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API
        version 1 when using Grab. Reverse geocodes a given coordinate and returns a legible address. Allows you to
        search for Places or points of interest near a given position.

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
            url_template=self._server.default("/places/v0/indexes/{IndexName}/search/position"),
            path_params=[param[str]("IndexName", index_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0IndexesSearchPositionRequest | PlacesV0IndexesSearchPositionRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchPlaceIndexForPositionResponse],
            error_mapper=search_place_index_for_position_error_mapper,
            request_options=request_options,
        )

    def search_place_index_for_suggestions(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchSuggestionsRequest | PlacesV0IndexesSearchSuggestionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchPlaceIndexForSuggestionsResponse, SearchPlaceIndexForSuggestionsErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Suggest
        or Autocomplete unless you require Grab data. SearchPlaceIndexForSuggestions is part of a previous Amazon
        Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete
        API (version 2). The version 2 Suggest operation gives better results for typeahead place search suggestions
        with fuzzy matching, while the version 2 Autocomplete operation gives better results for address completion
        based on partial input. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that
        the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet
        fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab.
        Generates suggestions for addresses and points of interest based on partial or misspelled free-form text. This
        operation is also known as autocomplete, autosuggest, or fuzzy matching. Optional parameters let you narrow your
        search results by bounding box or country, or bias your search toward a specific position on the globe. You can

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
            url_template=self._server.default("/places/v0/indexes/{IndexName}/search/suggestions"),
            path_params=[param[str]("IndexName", index_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PlacesV0IndexesSearchSuggestionsRequest | PlacesV0IndexesSearchSuggestionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchPlaceIndexForSuggestionsResponse],
            error_mapper=search_place_index_for_suggestions_error_mapper,
            request_options=request_options,
        )

    def search_text(
        self,
        *,
        key: str | None = None,
        body: V2SearchTextRequest | V2SearchTextRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchTextResponse, SearchTextErrorBody]:
        """SearchText searches for geocode and place information. You can then complete a follow-up query suggested from
        the Suggest API via a query id. For more information, see Search Text in the Amazon Location Service Developer
        Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/search-text"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2SearchTextRequest | V2SearchTextRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchTextResponse],
            error_mapper=search_text_error_mapper,
            request_options=request_options,
        )

    def snap_to_roads(
        self,
        *,
        key: str | None = None,
        body: V2SnapToRoadsRequest | V2SnapToRoadsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SnapToRoadsResponse, SnapToRoadsErrorBody]:
        """SnapToRoads matches GPS trace to roads most likely traveled on. For more information, see Snap to Roads in
        the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/snap-to-roads"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2SnapToRoadsRequest | V2SnapToRoadsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SnapToRoadsResponse],
            error_mapper=snap_to_roads_error_mapper,
            request_options=request_options,
        )

    def suggest(
        self,
        *,
        key: str | None = None,
        body: V2SuggestRequest | V2SuggestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SuggestResponse, SuggestErrorBody]:
        """Suggest provides intelligent predictions or recommendations based on the user's input or context, such as
        relevant places, points of interest, query terms or search category. It is designed to help users find places or
        point of interests candidates or identify a follow on query based on incomplete or misspelled queries. It
        returns a list of possible matches or refinements that can be used to formulate a more accurate query. Users can
        select the most appropriate suggestion and use it for further searching. The API provides options for filtering
        results by location and other attributes, and allows for additional features like phonemes and timezones. The
        response includes refined query terms and detailed place information. For more information, see Suggest in the
        Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/suggest"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2SuggestRequest | V2SuggestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SuggestResponse],
            error_mapper=suggest_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_tracker_consumer(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersConsumersRequest | TrackingV0TrackersConsumersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateTrackerConsumerErrorBody]:
        """Creates an association between a geofence collection and a tracker resource. This allows the tracker resource
        to communicate location data to the linked geofence collection. You can associate up to five geofence
        collections to each tracker resource. Currently not supported — Cross-account configurations, such as creating
        associations between a tracker resource in one account and a geofence collection in another account.

        Args:
            tracker_name: The name of the tracker resource to be associated with a geofence collection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/consumers"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersConsumersRequest | TrackingV0TrackersConsumersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_tracker_consumer_error_mapper,
            request_options=request_options,
        )

    async def autocomplete(
        self,
        *,
        key: str | None = None,
        body: V2AutocompleteRequest | V2AutocompleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AutocompleteResponse, AutocompleteErrorBody]:
        """Autocomplete completes potential places and addresses as the user types, based on the partial input. The API
        enhances the efficiency and accuracy of address by completing query based on a few entered keystrokes. It helps
        you by completing partial queries with valid address completion. Also, the API supports the filtering of results
        based on geographic location, country, or specific place types, and can be tailored using optional parameters
        like language and political views. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
        customers. For more information, see Autocomplete in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/autocomplete"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2AutocompleteRequest | V2AutocompleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AutocompleteResponse],
            error_mapper=autocomplete_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_device_position_history(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersDeletePositionsRequest | TrackingV0TrackersDeletePositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteDevicePositionHistoryResponse, BatchDeleteDevicePositionHistoryErrorBody]:
        """Deletes the position history of one or more devices from a tracker resource.

        Args:
            tracker_name: The name of the tracker resource to delete the device position history from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/delete-positions"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TrackingV0TrackersDeletePositionsRequest | TrackingV0TrackersDeletePositionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteDevicePositionHistoryResponse],
            error_mapper=batch_delete_device_position_history_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_geofence(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsDeleteGeofencesRequest | GeofencingV0CollectionsDeleteGeofencesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteGeofenceResponse, BatchDeleteGeofenceErrorBody]:
        """Deletes a batch of geofences from a geofence collection. This operation deletes the resource permanently.

        Args:
            collection_name: The geofence collection storing the geofences to be deleted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/delete-geofences"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsDeleteGeofencesRequest | GeofencingV0CollectionsDeleteGeofencesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteGeofenceResponse],
            error_mapper=batch_delete_geofence_error_mapper,
            request_options=request_options,
        )

    async def batch_get_device_position(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersGetPositionsRequest | TrackingV0TrackersGetPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetDevicePositionResponse, BatchGetDevicePositionErrorBody]:
        """Lists the latest device positions for requested devices.

        Args:
            tracker_name: The tracker resource retrieving the device position.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/get-positions"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersGetPositionsRequest | TrackingV0TrackersGetPositionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetDevicePositionResponse],
            error_mapper=batch_get_device_position_error_mapper,
            request_options=request_options,
        )

    async def batch_put_geofence(
        self,
        collection_name: str,
        *,
        body: GeofencingV0CollectionsPutGeofencesRequest | GeofencingV0CollectionsPutGeofencesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutGeofenceResponse, BatchPutGeofenceErrorBody]:
        """A batch request for storing geofence geometries into a given geofence collection, or updates the geometry of
        an existing geofence if a geofence ID is included in the request.

        Args:
            collection_name: The geofence collection storing the geofences.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/put-geofences"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsPutGeofencesRequest | GeofencingV0CollectionsPutGeofencesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchPutGeofenceResponse],
            error_mapper=batch_put_geofence_error_mapper,
            request_options=request_options,
        )

    async def calculate_isolines(
        self,
        *,
        key: str | None = None,
        body: V2IsolinesRequest | V2IsolinesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalculateIsolinesResponse, CalculateIsolinesErrorBody]:
        """Calculates areas that can be reached within specified time or distance thresholds from a given point. For
        example, you can use this operation to determine the area within a 30-minute drive of a store location, find
        neighborhoods within walking distance of a school, or identify delivery zones based on drive time. Isolines
        (also known as isochrones for time-based calculations) are useful for various applications including: Service
        area visualization - Show customers the area you can serve within promised delivery times Site selection -
        Analyze potential business locations based on population within travel distance Site selection - Determine areas
        that can be reached within specified response times Route preferences such as avoiding toll roads or ferries are
        treated as preferences rather than absolute restrictions. If a viable route cannot be calculated while honoring
        all preferences, some may be ignored. For more information, see Calculate isolines in the Amazon Location
        Service Developer Guide.

        Args:
            key: An Amazon Location Service API Key with access to this action. If omitted, the request must be signed
                using Signature Version 4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/isolines"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2IsolinesRequest | V2IsolinesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CalculateIsolinesResponse],
            error_mapper=calculate_isolines_error_mapper,
            request_options=request_options,
        )

    async def calculate_route(
        self,
        calculator_name: str,
        *,
        key: str | None = None,
        body: RoutesV0CalculatorsCalculateRouteRequest | RoutesV0CalculatorsCalculateRouteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalculateRouteResponse, CalculateRouteErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to
        CalculateRoutes or CalculateIsolines unless you require Grab data. CalculateRoute is part of a previous Amazon
        Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and complete
        API (version 2). The version 2 CalculateRoutes operation gives better results for point-to-point routing, while
        the version 2 CalculateIsolines operation adds support for calculating service areas and travel time envelopes.
        If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes API version 2
        is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported in Routes API
        version 2, we recommend you continue using API version 1 when using Grab. Calculates a route given the following
        required parameters: DeparturePosition and DestinationPosition. Requires that you first create a route
        calculator resource. By default, a request that doesn't specify a departure time uses the best time of day to
        travel with the best traffic conditions when calculating the route. Additional options include: Specifyi

        Args:
            calculator_name: The name of the route calculator resource that you want to use to calculate the route.
            key: The optional API key to authorize the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}/calculate/route"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RoutesV0CalculatorsCalculateRouteRequest | RoutesV0CalculatorsCalculateRouteRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CalculateRouteResponse],
            error_mapper=calculate_route_error_mapper,
            request_options=request_options,
        )

    async def calculate_route_matrix(
        self,
        calculator_name: str,
        *,
        key: str | None = None,
        body: (
            RoutesV0CalculatorsCalculateRouteMatrixRequest | RoutesV0CalculatorsCalculateRouteMatrixRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalculateRouteMatrixResponse, CalculateRouteMatrixErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2
        CalculateRouteMatrix unless you require Grab data. This version of CalculateRouteMatrix is part of a previous
        Amazon Location Service Routes API (version 1) which has been superseded by a more intuitive, powerful, and
        complete API (version 2). The version 2 CalculateRouteMatrix operation gives better results for matrix routing
        calculations. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Routes
        API version 2 is found under geo-routes or geo_routes, not under location. Since Grab is not yet fully supported
        in Routes API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Routes V2 API Reference or the Developer Guide. Calculates a route matrix given the following
        required parameters: DeparturePositions and DestinationPositions. CalculateRouteMatrix calculates routes and
        returns the travel time and travel distance from each departure position to each destination position in the
        request. For example, given departure positions A and B, and destination positions X and Y, Calcu

        Args:
            calculator_name: The name of the route calculator resource that you want to use to calculate the route
                matrix.
            key: The optional API key to authorize the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/routes/v0/calculators/{CalculatorName}/calculate/route-matrix"),
            path_params=[param[str]("CalculatorName", calculator_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RoutesV0CalculatorsCalculateRouteMatrixRequest
                    | RoutesV0CalculatorsCalculateRouteMatrixRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CalculateRouteMatrixResponse],
            error_mapper=calculate_route_matrix_error_mapper,
            request_options=request_options,
        )

    async def calculate_route_matrix_amazon_location_service_operations_api(
        self,
        *,
        key: str | None = None,
        body: V2RouteMatrixRequest | V2RouteMatrixRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        GeoRoutesCalculateRouteMatrixResponse, CalculateRouteMatrixAmazonLocationServiceOperationsApiErrorBody
    ]:
        """Use CalculateRouteMatrix to compute results for all pairs of Origins to Destinations. Each row corresponds to
        one entry in Origins. Each entry in the row corresponds to the route from that entry in Origins to an entry in
        Destinations positions. For more information, see Calculate route matrix in the Amazon Location Service
        Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/route-matrix"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2RouteMatrixRequest | V2RouteMatrixRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GeoRoutesCalculateRouteMatrixResponse],
            error_mapper=calculate_route_matrix_amazon_location_service_operations_api_error_mapper,
            request_options=request_options,
        )

    async def disassociate_tracker_consumer(
        self, tracker_name: str, consumer_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateTrackerConsumerErrorBody]:
        """Removes the association between a tracker resource and a geofence collection. Once you unlink a tracker
        resource from a geofence collection, the tracker positions will no longer be automatically evaluated against
        geofences.

        Args:
            tracker_name: The name of the tracker resource to be dissociated from the consumer.
            consumer_arn: The Amazon Resource Name (ARN) for the geofence collection to be disassociated from the
                tracker resource. Used when you need to specify a resource across all Amazon Web Services. Format
                example: arn:aws:geo:region:account-id:geofence-collection/ExampleGeofenceCollectionConsumer
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/consumers/{ConsumerArn}"),
            path_params=[param[str]("TrackerName", tracker_name), param[str]("ConsumerArn", consumer_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_tracker_consumer_error_mapper,
            request_options=request_options,
        )

    async def forecast_geofence_events(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsForecastGeofenceEventsRequest
            | GeofencingV0CollectionsForecastGeofenceEventsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ForecastGeofenceEventsResponse, ForecastGeofenceEventsErrorBody]:
        """This action forecasts future geofence events that are likely to occur within a specified time horizon if a
        device continues moving at its current speed. Each forecasted event is associated with a geofence from a
        provided geofence collection. A forecast event can have one of the following states: ENTER: The device position
        is outside the referenced geofence, but the device may cross into the geofence during the forecasting time
        horizon if it maintains its current speed. EXIT: The device position is inside the referenced geofence, but the
        device may leave the geofence during the forecasted time horizon if the device maintains it's current speed.
        IDLE:The device is inside the geofence, and it will remain inside the geofence through the end of the time
        horizon if the device maintains it's current speed. Heading direction is not considered in the current version.
        The API takes a conservative approach and includes events that can occur for any heading.

        Args:
            collection_name: The name of the geofence collection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/forecast-geofence-events"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GeofencingV0CollectionsForecastGeofenceEventsRequest
                    | GeofencingV0CollectionsForecastGeofenceEventsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ForecastGeofenceEventsResponse],
            error_mapper=forecast_geofence_events_error_mapper,
            request_options=request_options,
        )

    async def geocode(
        self,
        *,
        key: str | None = None,
        body: V2GeocodeRequest | V2GeocodeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GeocodeResponse, GeocodeErrorBody]:
        """Geocode converts a textual address or place into geographic coordinates. You can obtain geographic
        coordinates, address component, and other related information. It supports flexible queries, including free-form
        text or structured queries with components like street names, postal codes, and regions. The Geocode API can
        also provide additional features such as time zone information and the inclusion of political views. Not
        supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more information, see Geocode
        in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/geocode"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2GeocodeRequest | V2GeocodeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GeocodeResponse],
            error_mapper=geocode_error_mapper,
            request_options=request_options,
        )

    async def get_device_position_history(
        self,
        tracker_name: str,
        device_id: str,
        *,
        body: (
            TrackingV0TrackersDevicesListPositionsRequest | TrackingV0TrackersDevicesListPositionsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDevicePositionHistoryResponse, GetDevicePositionHistoryErrorBody]:
        """Retrieves the device position history from a tracker resource within a specified range of time. Device
        positions are deleted after 30 days.

        Args:
            tracker_name: The tracker resource receiving the request for the device position history.
            device_id: The device whose position history you want to retrieve.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/devices/{DeviceId}/list-positions"),
            path_params=[param[str]("TrackerName", tracker_name), param[str]("DeviceId", device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TrackingV0TrackersDevicesListPositionsRequest | TrackingV0TrackersDevicesListPositionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDevicePositionHistoryResponse],
            error_mapper=get_device_position_history_error_mapper,
            request_options=request_options,
        )

    async def get_geofence(
        self, collection_name: str, geofence_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGeofenceResponse, GetGeofenceErrorBody]:
        """Retrieves the geofence details from a geofence collection. The returned geometry will always match the
        geometry format used when the geofence was created.

        Args:
            collection_name: The geofence collection storing the target geofence.
            geofence_id: The geofence you're retrieving details for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/geofences/{GeofenceId}"),
            path_params=[param[str]("CollectionName", collection_name), param[str]("GeofenceId", geofence_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGeofenceResponse],
            error_mapper=get_geofence_error_mapper,
            request_options=request_options,
        )

    async def get_glyphs(
        self, font_stack: str, font_unicode_range: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGlyphsResponse, RawError]:
        """GetGlyphs returns the map's glyphs. For more information, see Style labels with glyphs in the Amazon Location
        Service Developer Guide.

        Args:
            font_stack: Name of the FontStack to retrieve. Example: Amazon Ember Bold,Noto Sans Bold. The supported font
                stacks are as follows: Amazon Ember Bold Amazon Ember Bold Italic Amazon Ember Bold,Noto Sans Bold
                Amazon Ember Bold,Noto Sans Bold,Noto Sans Arabic Bold Amazon Ember Condensed RC BdItalic Amazon Ember
                Condensed RC Bold Amazon Ember Condensed RC Bold Italic Amazon Ember Condensed RC Bold,Noto Sans Bold
                Amazon Ember Condensed RC Bold,Noto Sans Bold,Noto Sans Arabic Condensed Bold Amazon Ember Condensed RC
                Light Amazon Ember Condensed RC Light Italic Amazon Ember Condensed RC LtItalic Amazon Ember Co
            font_unicode_range: A Unicode range of characters to download glyphs for. This must be aligned to multiples
                of 256. Example: 0-255.pbf
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/glyphs/{FontStack}/{FontUnicodeRange}"),
            path_params=[param[str]("FontStack", font_stack), param[str]("FontUnicodeRange", font_unicode_range)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGlyphsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_map_glyphs(
        self,
        map_name: str,
        font_stack: str,
        font_unicode_range: str,
        *,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMapGlyphsResponse, GetMapGlyphsErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetGlyphs
        unless you require Grab data. GetMapGlyphs is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetGlyphs
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves glyphs used to display labels on a map.

        Args:
            map_name: The map resource associated with the glyph ﬁle.
            font_stack: A comma-separated list of fonts to load glyphs from in order of preference. For example, Noto
                Sans Regular, Arial Unicode. Valid font stacks for Esri styles: VectorEsriDarkGrayCanvas – Ubuntu Medium
                Italic | Ubuntu Medium | Ubuntu Italic | Ubuntu Regular | Ubuntu Bold VectorEsriLightGrayCanvas – Ubuntu
                Italic | Ubuntu Regular | Ubuntu Light | Ubuntu Bold VectorEsriTopographic – Noto Sans Italic | Noto
                Sans Regular | Noto Sans Bold | Noto Serif Regular | Roboto Condensed Light Italic VectorEsriStreets –
                Arial Regular | Arial Italic | Arial Bold VectorEsriNavigation – Arial Regular | Arial Itali
            font_unicode_range: A Unicode range of characters to download glyphs for. Each response will contain 256
                characters. For example, 0–255 includes all characters from range U+0000 to 00FF. Must be aligned to
                multiples of 256.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}/glyphs/{FontStack}/{FontUnicodeRange}"),
            path_params=[
                param[str]("MapName", map_name),
                param[str]("FontStack", font_stack),
                param[str]("FontUnicodeRange", font_unicode_range),
            ],
            query_params=[param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMapGlyphsResponse],
            error_mapper=get_map_glyphs_error_mapper,
            request_options=request_options,
        )

    async def get_map_sprites(
        self,
        map_name: str,
        file_name: str,
        *,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMapSpritesResponse, GetMapSpritesErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetSprites
        unless you require Grab data. GetMapSprites is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetSprites
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves the sprite sheet corresponding to a map resource. The sprite sheet is a PNG image paired with a
        JSON document describing the offsets of individual icons that will be displayed on a rendered map.

        Args:
            map_name: The map resource associated with the sprite ﬁle.
            file_name: The name of the sprite ﬁle. Use the following ﬁle names for the sprite sheet: sprites.png
                sprites@2x.png for high pixel density displays For the JSON document containing image offsets. Use the
                following ﬁle names: sprites.json sprites@2x.json for high pixel density displays
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}/sprites/{FileName}"),
            path_params=[param[str]("MapName", map_name), param[str]("FileName", file_name)],
            query_params=[param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMapSpritesResponse],
            error_mapper=get_map_sprites_error_mapper,
            request_options=request_options,
        )

    async def get_map_style_descriptor(
        self, map_name: str, *, key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMapStyleDescriptorResponse, GetMapStyleDescriptorErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to
        GetStyleDescriptor unless you require Grab data. GetMapStyleDescriptor is part of a previous Amazon Location
        Service Maps API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version
        2). The version 2 GetStyleDescriptor operation gives a better user experience and is compatible with the
        remainder of the V2 Maps API. If you are using an AWS SDK or the AWS CLI, note that the Maps API version 2 is
        found under geo-maps or geo_maps, not under location. Since Grab is not yet fully supported in Maps API version
        2, we recommend you continue using API version 1 when using Grab. Start your version 2 API journey with the Maps
        V2 API Reference or the Developer Guide. Retrieves the map style descriptor from a map resource. The style
        descriptor contains speciﬁcations on how features render on a map. For example, what data to display, what order
        to display the data in, and the style for the data. Style descriptors follow the Mapbox Style Specification.

        Args:
            map_name: The map resource to retrieve the style descriptor from.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}/style-descriptor"),
            path_params=[param[str]("MapName", map_name)],
            query_params=[param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMapStyleDescriptorResponse],
            error_mapper=get_map_style_descriptor_error_mapper,
            request_options=request_options,
        )

    async def get_map_tile(
        self,
        map_name: str,
        z: str,
        x: str,
        y: str,
        *,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMapTileResponse, GetMapTileErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend upgrading to GetTile
        unless you require Grab data. GetMapTile is part of a previous Amazon Location Service Maps API (version 1)
        which has been superseded by a more intuitive, powerful, and complete API (version 2). The version 2 GetTile
        operation gives a better user experience and is compatible with the remainder of the V2 Maps API. If you are
        using an AWS SDK or the AWS CLI, note that the Maps API version 2 is found under geo-maps or geo_maps, not under
        location. Since Grab is not yet fully supported in Maps API version 2, we recommend you continue using API
        version 1 when using Grab. Start your version 2 API journey with the Maps V2 API Reference or the Developer
        Guide. Retrieves a vector data tile from the map resource. Map tiles are used by clients to render a map.
        they're addressed using a grid arrangement with an X coordinate, Y coordinate, and Z (zoom) level. The origin
        (0, 0) is the top left of the map. Increasing the zoom level by 1 doubles both the X and Y dimensions, so a tile
        containing data for the entire world at (0/0/0) will be split into 4 tiles at zoom 1 (1/0/0, 1/0/1, 1/1/0, 1/1

        Args:
            map_name: The map resource to retrieve the map tiles from.
            z: The zoom value for the map tile.
            x: The X axis value for the map tile.
            y: The Y axis value for the map tile.
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/maps/v0/maps/{MapName}/tiles/{Z}/{X}/{Y}"),
            path_params=[param[str]("MapName", map_name), param[str]("Z", z), param[str]("X", x), param[str]("Y", y)],
            query_params=[param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMapTileResponse],
            error_mapper=get_map_tile_error_mapper,
            request_options=request_options,
        )

    async def get_sprites(
        self,
        file_name: str,
        style: StyleOrStr,
        color_scheme: ColorSchemeOrStr,
        variant: VariantOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSpritesResponse, RawError]:
        r"""GetSprites returns the map's sprites. For more information, see Style iconography with sprites in the Amazon
        Location Service Developer Guide.

        Args:
            file_name: Sprites API: The name of the sprite ﬁle to retrieve, following pattern sprites(@2x)?\.(png|json).
                Example: sprites.png
            style: Style specifies the desired map style for the Sprites APIs.
            color_scheme: Sets the color tone for the map sprites, such as dark and light. Example: Light Default value:
                Light Valid values for ColorScheme are case sensitive.
            variant: Optimizes map styles for specific use case or industry. You can choose allowed variant only with
                Standard map style. Example: Default Valid values for Variant are case sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/styles/{Style}/{ColorScheme}/{Variant}/sprites/{FileName}"),
            path_params=[
                param[str]("FileName", file_name),
                param[StyleOrStr]("Style", style),
                param[ColorSchemeOrStr]("ColorScheme", color_scheme),
                param[VariantOrStr]("Variant", variant),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSpritesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_static_map(
        self,
        file_name: str,
        height: int,
        width: int,
        *,
        bounding_box: str | None = None,
        bounded_positions: str | None = None,
        center: str | None = None,
        color_scheme: ColorSchemeVariantNzclcaOrStr | None = None,
        compact_overlay: str | None = None,
        crop_labels: bool | None = None,
        geojson_overlay: str | None = None,
        key: str | None = None,
        label_size: LabelSizeOrStr | None = None,
        lang: str | None = None,
        padding: int | None = None,
        political_view: str | None = None,
        pois: PoisOrStr | None = None,
        radius: int | None = None,
        scale_unit: ScaleUnitOrStr | None = None,
        style: StyleGetStaticMapOrStr | None = None,
        zoom: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStaticMapResponse, GetStaticMapErrorBody]:
        """GetStaticMap provides high-quality static map images with customizable options. You can modify the map's
        appearance and overlay additional information. It's an ideal solution for applications requiring tailored static
        map snapshots. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. For more
        information, see the following topics in the Amazon Location Service Developer Guide: Static maps Customize
        static maps Overlay on the static map

        Args:
            file_name: The map scaling parameter to size the image, icons, and labels. It follows the pattern of
                ^map(@2x)?$. Example: map, map@2x
            height: Specifies the height of the map image.
            width: Specifies the width of the map image.
            bounding_box: Takes in two pairs of coordinates in World Geodetic System (WGS 84) format: [longitude,
                latitude], denoting south-westerly and north-easterly edges of the image. The underlying area becomes
                the view of the image. Example: -123.17075,49.26959,-123.08125,49.31429
            bounded_positions: Takes in two or more pair of coordinates in World Geodetic System (WGS 84) format:
                [longitude, latitude], with each coordinate separated by a comma. The API will generate an image to
                encompass all of the provided coordinates. Cannot be used with Zoom and or Radius Example:
                97.170451,78.039098,99.045536,27.176178
            center: Takes in a pair of coordinates in World Geodetic System (WGS 84) format: [longitude, latitude],
                which becomes the center point of the image. This parameter requires that either zoom or radius is set.
                Cannot be used with Zoom and or Radius Example: 49.295,-123.108
            color_scheme: Sets the color tone for the map, such as dark and light. Example: Light Default value: Light
                Valid values for ColorScheme are case sensitive.
            compact_overlay: Takes in a string to draw geometries on the image. The input is a comma separated format as
                follows format: [Lon, Lat] Example:
                line:-122.407653,37.798557,-122.413291,37.802443;color=%23DD0000;width=7;outline-color=#00DD00;outline-width=5yd|point:-122.40572,37.80004;label=Fog
                Hill Market;size=large;text-color=%23DD0000;color=#EE4B2B Currently it supports the following geometry
                types: point, line and polygon. It does not support multiPoint , multiLine and multiPolgyon.
            crop_labels: It is a flag that takes in true or false. It prevents the labels that are on the edge of the
                image from being cut or obscured.
            geojson_overlay: Takes in a string to draw geometries on the image. The input is a valid GeoJSON collection
                object. Example: {"type":"FeatureCollection","features":
                [{"type":"Feature","geometry":{"type":"MultiPoint","coordinates":
                [[-90.076345,51.504107],[-0.074451,51.506892]]},"properties": {"color":"#00DD00"}}]}
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            label_size: Overrides the label size auto-calculated by FileName. Takes in one of the values - Small or
                Large.
            lang: Specifies the language on the map labels using the BCP 47 language tag, limited to ISO 639-1
                two-letter language codes. If the specified language data isn't available for the map image, the labels
                will default to the regional primary language. Supported codes: ar as az be bg bn bs ca cs cy da de el
                en es et eu fi fo fr ga gl gn gu he hi hr hu hy id is it ja ka kk km kn ko ky lt lv mk ml mr ms mt my nl
                no or pa pl pt ro ru sk sl sq sr sv ta te th tr uk uz vi zh
            padding: Applies additional space (in pixels) around overlay feature to prevent them from being cut or
                obscured. Value for max and min is determined by: Min: 1 Max: min(height, width)/4 Example: 100
            political_view: Specifies the political view, using ISO 3166-2 or ISO 3166-3 country code format. The
                following political views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice
                Field and Tierra Del Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands
                EGY: Egypt's view on Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi
                Triangle MAR: Morocco's view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the
                Halaib Triangle SRB: Serbia's view on Kosovo, Vukovar, and Sarengrad Islands SUR: Suriname's view on the
                Co
            pois: Determines if the result image will display icons representing points of interest on the map.
            radius: Used with center parameter, it specifies the zoom of the image where you can control it on a
                granular level. Takes in any value &gt;= 1. Example: 1500 Cannot be used with Zoom. Unit: Meters
            scale_unit: Displays a scale on the bottom right of the map image with the unit specified in the input.
                Example: KilometersMiles, Miles, Kilometers, MilesKilometers
            style: Style specifies the desired map style.
            zoom: Specifies the zoom level of the map image. Cannot be used with Radius.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/static/{FileName}"),
            path_params=[param[str]("FileName", file_name)],
            query_params=[
                param[int]("height", height),
                param[int]("width", width),
                param[str | None]("bounding-box", bounding_box),
                param[str | None]("bounded-positions", bounded_positions),
                param[str | None]("center", center),
                param[ColorSchemeVariantNzclcaOrStr | None]("color-scheme", color_scheme),
                param[str | None]("compact-overlay", compact_overlay),
                param[bool | None]("crop-labels", crop_labels),
                param[str | None]("geojson-overlay", geojson_overlay),
                param[str | None]("key", key),
                param[LabelSizeOrStr | None]("label-size", label_size),
                param[str | None]("lang", lang),
                param[int | None]("padding", padding),
                param[str | None]("political-view", political_view),
                param[PoisOrStr | None]("pois", pois),
                param[int | None]("radius", radius),
                param[ScaleUnitOrStr | None]("scale-unit", scale_unit),
                param[StyleGetStaticMapOrStr | None]("style", style),
                param[float | None]("zoom", zoom),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStaticMapResponse],
            error_mapper=get_static_map_error_mapper,
            request_options=request_options,
        )

    async def get_style_descriptor(
        self,
        style: StyleOrStr,
        *,
        color_scheme: ColorSchemeVariantNzclcaOrStr | None = None,
        political_view: str | None = None,
        terrain: TerrainOrStr | None = None,
        contour_density: ContourDensityOrStr | None = None,
        traffic: TrafficOrStr | None = None,
        travel_modes: list[TravelModeOrStr] | None = None,
        buildings: BuildingsOrStr | None = None,
        poi_density: PoiDensityOrStr | None = None,
        poi_categories: list[PoiCategoryOrStr] | None = None,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStyleDescriptorResponse, RawError]:
        """GetStyleDescriptor returns information about the style. For more information, see Style dynamic maps in the
        Amazon Location Service Developer Guide.

        Args:
            style: Style specifies the desired map style. For GrabMaps customers, ap-southeast-1 and ap-southeast-5
                regions support only the Standard and Monochrome values.
            color_scheme: Sets the color tone for the map, such as dark and light. Example: Light Default value: Light
                Valid values for ColorScheme are case sensitive.
            political_view: Specifies the political view using ISO 3166-2 or ISO 3166-3 country code format. Not
                supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. The following political
                views are currently supported: ARG: Argentina's view on the Southern Patagonian Ice Field and Tierra Del
                Fuego, including the Falkland Islands, South Georgia, and South Sandwich Islands EGY: Egypt's view on
                Bir Tawil IND: India's view on Gilgit-Baltistan KEN: Kenya's view on the Ilemi Triangle MAR: Morocco's
                view on Western Sahara RUS: Russia's view on Crimea SDN: Sudan's view on the Halaib Triangle SRB: Serb
            terrain: Adjusts how physical terrain details are rendered on the map. Not supported in ap-southeast-1 and
                ap-southeast-5 regions for GrabMaps customers. The following terrain styles are currently supported:
                Hillshade: Displays the physical terrain details through shading and highlighting of elevation change
                and geographic features. Terrain3D: Displays physical terrain details and elevations as a
                three-dimensional model. Hillshade is valid only for the Standard and Monochrome map styles.
            contour_density: Displays the shape and steepness of terrain features using elevation lines. The density
                value controls how densely the available contour line information is rendered on the map. Not supported
                in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid for all map
                styles except Satellite.
            traffic: Displays real-time traffic information overlay on map, such as incident events and flow events. Not
                supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. This parameter is valid
                for all map styles except Satellite.
            travel_modes: Renders additional map information relevant to selected travel modes. Information for multiple
                travel modes can be displayed simultaneously, although this increases the overall information density
                rendered on the map. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
                This parameter is valid for all map styles except Satellite.
            buildings: Adjusts how building details are rendered on the map. The following building styles are currently
                supported: Buildings3D: Displays buildings as three-dimensional extrusions on the map. Buildings3D is
                valid only for the Standard and Monochrome map styles.
            poi_density: Controls how densely points of interest are rendered on the map. The density value controls the
                zoom level at which each category of points of interest appears, and how quickly less prominent points
                of interest are revealed as you zoom in. Denser values display more points of interest at lower zoom
                levels. Use Off to hide all points of interest. When you omit this parameter, the map renders at Default
                density. The difference between density values is most noticeable at mid-range zoom levels. At high zoom
                levels, all density values converge on displaying every available point of interest. This
            poi_categories: Renders only the specified categories of points of interest. When you omit this parameter,
                the map renders all categories. The following categories are currently supported: FoodAndDrink
                Entertainment SightsAndMuseums Transportation Accommodations LeisureAndOutdoor Shopping
                BusinessAndServices FacilitiesAndBuildings Specify each category as a separate poi-categories query
                parameter. Duplicate values are rejected. This parameter has no effect when poi-density is set to Off,
                which hides all points of interest regardless of category. This parameter is valid only for the Standard
                and Hybrid map sty
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/styles/{Style}/descriptor"),
            path_params=[param[StyleOrStr]("Style", style)],
            query_params=[
                param[ColorSchemeVariantNzclcaOrStr | None]("color-scheme", color_scheme),
                param[str | None]("political-view", political_view),
                param[TerrainOrStr | None]("terrain", terrain),
                param[ContourDensityOrStr | None]("contour-density", contour_density),
                param[TrafficOrStr | None]("traffic", traffic),
                param[list[TravelModeOrStr] | None]("travel-modes", travel_modes),
                param[BuildingsOrStr | None]("buildings", buildings),
                param[PoiDensityOrStr | None]("poi-density", poi_density),
                param[list[PoiCategoryOrStr] | None]("poi-categories", poi_categories),
                param[str | None]("key", key),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStyleDescriptorResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_tile(
        self,
        tileset: str,
        z: str,
        x: str,
        y: str,
        *,
        additional_features: list[AdditionalFeatureOrStr] | None = None,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTileResponse, GetTileErrorBody]:
        """GetTile returns a tile. Map tiles are used by clients to render a map. They're addressed using a grid
        arrangement with an X coordinate, Y coordinate, and Z (zoom) level. For more information, see Tiles in the
        Amazon Location Service Developer Guide.

        Args:
            tileset: Specifies the desired tile set. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions
                support only the vector.basemap value. Valid Values: raster.satellite | vector.basemap | vector.traffic
                | raster.dem
            z: The zoom value for the map tile.
            x: The X axis value for the map tile.
            y: The Y axis value for the map tile.
            additional_features: A list of optional additional parameters such as map styles that can be requested for
                each result. Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/v2/tiles/{Tileset}/{Z}/{X}/{Y}"),
            path_params=[param[str]("Tileset", tileset), param[str]("Z", z), param[str]("X", x), param[str]("Y", y)],
            query_params=[
                param[list[AdditionalFeatureOrStr] | None]("additional-features", additional_features),
                param[str | None]("key", key),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTileResponse],
            error_mapper=get_tile_error_mapper,
            request_options=request_options,
        )

    async def list_device_positions(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersListPositionsRequest | TrackingV0TrackersListPositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevicePositionsResponse, ListDevicePositionsErrorBody]:
        """A batch request to retrieve all device positions.

        Args:
            tracker_name: The tracker resource containing the requested devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/list-positions"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersListPositionsRequest | TrackingV0TrackersListPositionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDevicePositionsResponse],
            error_mapper=list_device_positions_error_mapper,
            request_options=request_options,
        )

    async def list_geofences(
        self,
        collection_name: str,
        *,
        body: (
            GeofencingV0CollectionsListGeofencesRequest | GeofencingV0CollectionsListGeofencesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGeofencesResponse, ListGeofencesErrorBody]:
        """Lists geofences stored in a given geofence collection.

        Args:
            collection_name: The name of the geofence collection storing the list of geofences.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/list-geofences"),
            path_params=[param[str]("CollectionName", collection_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsListGeofencesRequest | GeofencingV0CollectionsListGeofencesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGeofencesResponse],
            error_mapper=list_geofences_error_mapper,
            request_options=request_options,
        )

    async def list_tracker_consumers(
        self,
        tracker_name: str,
        *,
        body: TrackingV0TrackersListConsumersRequest | TrackingV0TrackersListConsumersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrackerConsumersResponse, ListTrackerConsumersErrorBody]:
        """Lists geofence collections currently associated to the given tracker resource.

        Args:
            tracker_name: The tracker resource whose associated geofence collections you want to list.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tracking/v0/trackers/{TrackerName}/list-consumers"),
            path_params=[param[str]("TrackerName", tracker_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrackingV0TrackersListConsumersRequest | TrackingV0TrackersListConsumersRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTrackerConsumersResponse],
            error_mapper=list_tracker_consumers_error_mapper,
            request_options=request_options,
        )

    async def optimize_waypoints(
        self,
        *,
        key: str | None = None,
        body: V2OptimizeWaypointsRequest | V2OptimizeWaypointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[OptimizeWaypointsResponse, OptimizeWaypointsErrorBody]:
        """OptimizeWaypoints calculates the optimal order to travel between a set of waypoints to minimize either the
        travel time or the distance travelled during the journey, based on road network restrictions and the traffic
        pattern data. For more information, see Optimize waypoints in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/optimize-waypoints"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2OptimizeWaypointsRequest | V2OptimizeWaypointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[OptimizeWaypointsResponse],
            error_mapper=optimize_waypoints_error_mapper,
            request_options=request_options,
        )

    async def put_geofence(
        self,
        collection_name: str,
        geofence_id: str,
        *,
        body: GeofencingV0CollectionsGeofencesRequest | GeofencingV0CollectionsGeofencesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutGeofenceResponse, PutGeofenceErrorBody]:
        """Stores a geofence geometry in a given geofence collection, or updates the geometry of an existing geofence if
        a geofence ID is included in the request.

        Args:
            collection_name: The geofence collection to store the geofence in.
            geofence_id: An identifier for the geofence. For example, ExampleGeofence-1.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/geofencing/v0/collections/{CollectionName}/geofences/{GeofenceId}"),
            path_params=[param[str]("CollectionName", collection_name), param[str]("GeofenceId", geofence_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GeofencingV0CollectionsGeofencesRequest | GeofencingV0CollectionsGeofencesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutGeofenceResponse],
            error_mapper=put_geofence_error_mapper,
            request_options=request_options,
        )

    async def reverse_geocode(
        self,
        *,
        key: str | None = None,
        body: V2ReverseGeocodeRequest | V2ReverseGeocodeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReverseGeocodeResponse, ReverseGeocodeErrorBody]:
        """ReverseGeocode converts geographic coordinates into a human-readable address or place. You can obtain address
        component, and other related information such as place type, category, street information. The Reverse Geocode
        API supports filtering to on place type so that you can refine result based on your need. Also, The Reverse
        Geocode API can also provide additional features such as time zone information and the inclusion of political
        views. For more information, see Reverse Geocode in the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/reverse-geocode"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ReverseGeocodeRequest | V2ReverseGeocodeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReverseGeocodeResponse],
            error_mapper=reverse_geocode_error_mapper,
            request_options=request_options,
        )

    async def search_nearby(
        self,
        *,
        key: str | None = None,
        body: V2SearchNearbyRequest | V2SearchNearbyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchNearbyResponse, SearchNearbyErrorBody]:
        """SearchNearby queries for points of interest within a radius from a central coordinates, returning place
        results with optional filters such as categories, business chains, food types and more. The API returns details
        such as a place name, address, phone, category, food type, contact, opening hours. Also, the API can return
        phonemes, time zones and more based on requested parameters. Not supported in ap-southeast-1 and ap-southeast-5
        regions for GrabMaps customers. For more information, see Search Nearby in the Amazon Location Service Developer
        Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/search-nearby"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2SearchNearbyRequest | V2SearchNearbyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchNearbyResponse],
            error_mapper=search_nearby_error_mapper,
            request_options=request_options,
        )

    async def search_place_index_for_position(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchPositionRequest | PlacesV0IndexesSearchPositionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchPlaceIndexForPositionResponse, SearchPlaceIndexForPositionErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to
        ReverseGeocode or SearchNearby unless you require Grab data. SearchPlaceIndexForPosition is part of a previous
        Amazon Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and
        complete API (version 2). The version 2 ReverseGeocode operation gives better results in the address
        reverse-geocoding use case, while the version 2 SearchNearby operation gives better results when searching for
        businesses and points of interest near a specific location. If you are using an Amazon Web Services SDK or the
        Amazon Web Services CLI, note that the Places API version 2 is found under geo-places or geo_places, not under
        location. Since Grab is not yet fully supported in Places API version 2, we recommend you continue using API
        version 1 when using Grab. Reverse geocodes a given coordinate and returns a legible address. Allows you to
        search for Places or points of interest near a given position.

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
            url_template=self._server.default("/places/v0/indexes/{IndexName}/search/position"),
            path_params=[param[str]("IndexName", index_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0IndexesSearchPositionRequest | PlacesV0IndexesSearchPositionRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchPlaceIndexForPositionResponse],
            error_mapper=search_place_index_for_position_error_mapper,
            request_options=request_options,
        )

    async def search_place_index_for_suggestions(
        self,
        index_name: str,
        *,
        key: str | None = None,
        body: PlacesV0IndexesSearchSuggestionsRequest | PlacesV0IndexesSearchSuggestionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchPlaceIndexForSuggestionsResponse, SearchPlaceIndexForSuggestionsErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to Suggest
        or Autocomplete unless you require Grab data. SearchPlaceIndexForSuggestions is part of a previous Amazon
        Location Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete
        API (version 2). The version 2 Suggest operation gives better results for typeahead place search suggestions
        with fuzzy matching, while the version 2 Autocomplete operation gives better results for address completion
        based on partial input. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that
        the Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet
        fully supported in Places API version 2, we recommend you continue using API version 1 when using Grab.
        Generates suggestions for addresses and points of interest based on partial or misspelled free-form text. This
        operation is also known as autocomplete, autosuggest, or fuzzy matching. Optional parameters let you narrow your
        search results by bounding box or country, or bias your search toward a specific position on the globe. You can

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
            url_template=self._server.default("/places/v0/indexes/{IndexName}/search/suggestions"),
            path_params=[param[str]("IndexName", index_name)],
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PlacesV0IndexesSearchSuggestionsRequest | PlacesV0IndexesSearchSuggestionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchPlaceIndexForSuggestionsResponse],
            error_mapper=search_place_index_for_suggestions_error_mapper,
            request_options=request_options,
        )

    async def search_text(
        self,
        *,
        key: str | None = None,
        body: V2SearchTextRequest | V2SearchTextRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchTextResponse, SearchTextErrorBody]:
        """SearchText searches for geocode and place information. You can then complete a follow-up query suggested from
        the Suggest API via a query id. For more information, see Search Text in the Amazon Location Service Developer
        Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/search-text"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2SearchTextRequest | V2SearchTextRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchTextResponse],
            error_mapper=search_text_error_mapper,
            request_options=request_options,
        )

    async def snap_to_roads(
        self,
        *,
        key: str | None = None,
        body: V2SnapToRoadsRequest | V2SnapToRoadsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SnapToRoadsResponse, SnapToRoadsErrorBody]:
        """SnapToRoads matches GPS trace to roads most likely traveled on. For more information, see Snap to Roads in
        the Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/v2/snap-to-roads"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2SnapToRoadsRequest | V2SnapToRoadsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SnapToRoadsResponse],
            error_mapper=snap_to_roads_error_mapper,
            request_options=request_options,
        )

    async def suggest(
        self,
        *,
        key: str | None = None,
        body: V2SuggestRequest | V2SuggestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SuggestResponse, SuggestErrorBody]:
        """Suggest provides intelligent predictions or recommendations based on the user's input or context, such as
        relevant places, points of interest, query terms or search category. It is designed to help users find places or
        point of interests candidates or identify a follow on query based on incomplete or misspelled queries. It
        returns a list of possible matches or refinements that can be used to formulate a more accurate query. Users can
        select the most appropriate suggestion and use it for further searching. The API provides options for filtering
        results by location and other attributes, and allows for additional features like phonemes and timezones. The
        response includes refined query terms and detailed place information. For more information, see Suggest in the
        Amazon Location Service Developer Guide.

        Args:
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/v2/suggest"),
            query_params=[param[str | None]("key", key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2SuggestRequest | V2SuggestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SuggestResponse],
            error_mapper=suggest_error_mapper,
            request_options=request_options,
        )
