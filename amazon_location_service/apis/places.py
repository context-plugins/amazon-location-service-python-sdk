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
from ..errors.create_place_index_error import CreatePlaceIndexErrorBody, create_place_index_error_mapper
from ..errors.delete_place_index_error import DeletePlaceIndexErrorBody, delete_place_index_error_mapper
from ..errors.describe_place_index_error import DescribePlaceIndexErrorBody, describe_place_index_error_mapper
from ..errors.get_place_amazon_location_service_places_api_error import (
    GetPlaceAmazonLocationServicePlacesApiErrorBody,
    get_place_amazon_location_service_places_api_error_mapper,
)
from ..errors.get_place_error import GetPlaceErrorBody, get_place_error_mapper
from ..errors.list_place_indexes_error import ListPlaceIndexesErrorBody, list_place_indexes_error_mapper
from ..errors.update_place_index_error import UpdatePlaceIndexErrorBody, update_place_index_error_mapper
from ..models.create_place_index_response import CreatePlaceIndexResponse
from ..models.describe_place_index_response import DescribePlaceIndexResponse
from ..models.enums.additional_feature_amazon_location_service_places_api import (
    AdditionalFeatureAmazonLocationServicePlacesApiOrStr,
)
from ..models.enums.address_names_mode_amazon_location_service_places_api import (
    AddressNamesModeAmazonLocationServicePlacesApiOrStr,
)
from ..models.enums.intended_use_amazon_location_service_places_api import (
    IntendedUseAmazonLocationServicePlacesApiOrStr,
)
from ..models.geo_places_get_place_response import GeoPlacesGetPlaceResponse
from ..models.get_place_response import GetPlaceResponse
from ..models.list_place_indexes_response import ListPlaceIndexesResponse
from ..models.places_v0_indexes_request import PlacesV0IndexesRequest, PlacesV0IndexesRequestDict
from ..models.places_v0_indexes_request_update_place_index import (
    PlacesV0IndexesRequestUpdatePlaceIndex,
    PlacesV0IndexesRequestUpdatePlaceIndexDict,
)
from ..models.places_v0_list_indexes_request import PlacesV0ListIndexesRequest, PlacesV0ListIndexesRequestDict
from ..models.update_place_index_response import UpdatePlaceIndexResponse
from ..server.server import Server


class Places:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PlacesWithRawResponse(client, server, auth)

    def create_place_index(
        self,
        *,
        body: PlacesV0IndexesRequest | PlacesV0IndexesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePlaceIndexResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. CreatePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Creates a place index resource in your Amazon
        Web Services account. Use a place index resource to geocode addresses and other text queries by using the
        SearchPlaceIndexForText operation, and reverse geocode coordinates by using the SearchPlaceIndexForPosition
        operation, and enable autosuggestions by using the SearchPlaceIndexForSuggestions operation. If your applicat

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
        return unwrap(self._with_raw_response.create_place_index(body=body, request_options=request_options))

    def delete_place_index(
        self, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. DeletePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Deletes a place index resource from your Amazon
        Web Services account. This operation deletes the resource permanently.

        Args:
            index_name: The name of the place index resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_place_index(index_name, request_options=request_options))

    def describe_place_index(
        self, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribePlaceIndexResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. DescribePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Retrieves the place index resource details.

        Args:
            index_name: The name of the place index resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_place_index(index_name, request_options=request_options))

    def get_place(
        self,
        index_name: str,
        place_id: str,
        *,
        language: str | None = None,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPlaceResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2
        GetPlace operation unless you require Grab data. This version of GetPlace is part of a previous Amazon Location
        Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). Version 2 of the GetPlace operation interoperates with the rest of the Places V2 API, while this
        version does not. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully
        supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Places V2 API Reference or the Developer Guide. Finds a place by its unique ID. A
        PlaceId is returned by other search operations. A PlaceId is valid only if all of the following are the same in
        the original search request and the call to GetPlace. Customer Amazon Web Services account Amazon Web Services
        Region Data provider specified in the place index resource If your Place index resource is configured

        Args:
            index_name: The name of the place index resource that you want to use for the search.
            place_id: The identifier of the place to find.
            language: The preferred language used to return results. The value must be a valid BCP 47 language tag, for
                example, en for English. This setting affects the languages used in the results, but not the results
                themselves. If no language is specified, or not supported for a particular result, the partner
                automatically chooses a language for the result. For an example, we'll use the Greek language. You
                search for a location around Athens, Greece, with the language parameter set to en. The city in the
                results will most likely be returned as Athens. If you set the language parameter to el, for Greek, then
                th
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
            self._with_raw_response.get_place(
                index_name, place_id, language=language, key=key, request_options=request_options
            ),
        )

    def get_place_amazon_location_service_places_api(
        self,
        place_id: str,
        *,
        additional_features: list[AdditionalFeatureAmazonLocationServicePlacesApiOrStr] | None = None,
        language: str | None = None,
        political_view: str | None = None,
        intended_use: IntendedUseAmazonLocationServicePlacesApiOrStr | None = None,
        key: str | None = None,
        address_names_mode: AddressNamesModeAmazonLocationServicePlacesApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GeoPlacesGetPlaceResponse:
        """GetPlace finds a place by its unique ID. A PlaceId is returned by other place operations. For more
        information, see GetPlace in the Amazon Location Service Developer Guide.

        Args:
            place_id: The PlaceId of the place you wish to receive the information for.
            additional_features: A list of optional additional parameters such as time zone that can be requested for
                each result. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the TimeZone
                value.
            language: A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data
                for the result in the requested language, data will be returned in the default language for the entry.
                For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the following codes: en,
                id, km, lo, ms, my, pt, th, tl, vi, zh
            political_view: The alpha-2 or alpha-3 character code for the political view of a country. The political
                view applies to the results of the request to represent unresolved territorial claims through the point
                of view of the specified country. Not supported in ap-southeast-1 and ap-southeast-5 regions for
                GrabMaps customers.
            intended_use: Indicates if the query results will be persisted in customer infrastructure. Defaults to
                SingleUse (not stored). Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
                customers. When storing GetPlace responses, you must set this field to Storage to comply with the terms
                of service. These requests will be charged at a higher rate. Please review the user agreement and
                service pricing structure to determine the correct setting for your use case.
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            address_names_mode: Specifies how address names are returned. When set to Administrative, the service
                returns the official administrative names for address components. Administrative currently applies only
                to addresses in the United States.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_place_amazon_location_service_places_api(
                place_id,
                additional_features=additional_features,
                language=language,
                political_view=political_view,
                intended_use=intended_use,
                key=key,
                address_names_mode=address_names_mode,
                request_options=request_options,
            ),
        )

    def list_place_indexes(
        self,
        *,
        body: PlacesV0ListIndexesRequest | PlacesV0ListIndexesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPlaceIndexesResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. ListPlaceIndexes is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Lists place index resources in your Amazon Web
        Services account.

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
        return unwrap(self._with_raw_response.list_place_indexes(body=body, request_options=request_options))

    def update_place_index(
        self,
        index_name: str,
        *,
        body: PlacesV0IndexesRequestUpdatePlaceIndex | PlacesV0IndexesRequestUpdatePlaceIndexDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePlaceIndexResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. UpdatePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Updates the specified properties of a given
        place index resource.

        Args:
            index_name: The name of the place index resource to update.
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
            self._with_raw_response.update_place_index(index_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PlacesWithRawResponse:
        return self._with_raw_response


class AsyncPlaces:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPlacesWithRawResponse(client, server, auth)

    async def create_place_index(
        self,
        *,
        body: PlacesV0IndexesRequest | PlacesV0IndexesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePlaceIndexResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. CreatePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Creates a place index resource in your Amazon
        Web Services account. Use a place index resource to geocode addresses and other text queries by using the
        SearchPlaceIndexForText operation, and reverse geocode coordinates by using the SearchPlaceIndexForPosition
        operation, and enable autosuggestions by using the SearchPlaceIndexForSuggestions operation. If your applicat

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
        return unwrap(await self._with_raw_response.create_place_index(body=body, request_options=request_options))

    async def delete_place_index(
        self, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. DeletePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Deletes a place index resource from your Amazon
        Web Services account. This operation deletes the resource permanently.

        Args:
            index_name: The name of the place index resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_place_index(index_name, request_options=request_options))

    async def describe_place_index(
        self, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribePlaceIndexResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. DescribePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Retrieves the place index resource details.

        Args:
            index_name: The name of the place index resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_place_index(index_name, request_options=request_options))

    async def get_place(
        self,
        index_name: str,
        place_id: str,
        *,
        language: str | None = None,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPlaceResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2
        GetPlace operation unless you require Grab data. This version of GetPlace is part of a previous Amazon Location
        Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). Version 2 of the GetPlace operation interoperates with the rest of the Places V2 API, while this
        version does not. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully
        supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Places V2 API Reference or the Developer Guide. Finds a place by its unique ID. A
        PlaceId is returned by other search operations. A PlaceId is valid only if all of the following are the same in
        the original search request and the call to GetPlace. Customer Amazon Web Services account Amazon Web Services
        Region Data provider specified in the place index resource If your Place index resource is configured

        Args:
            index_name: The name of the place index resource that you want to use for the search.
            place_id: The identifier of the place to find.
            language: The preferred language used to return results. The value must be a valid BCP 47 language tag, for
                example, en for English. This setting affects the languages used in the results, but not the results
                themselves. If no language is specified, or not supported for a particular result, the partner
                automatically chooses a language for the result. For an example, we'll use the Greek language. You
                search for a location around Athens, Greece, with the language parameter set to en. The city in the
                results will most likely be returned as Athens. If you set the language parameter to el, for Greek, then
                th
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
            await self._with_raw_response.get_place(
                index_name, place_id, language=language, key=key, request_options=request_options
            ),
        )

    async def get_place_amazon_location_service_places_api(
        self,
        place_id: str,
        *,
        additional_features: list[AdditionalFeatureAmazonLocationServicePlacesApiOrStr] | None = None,
        language: str | None = None,
        political_view: str | None = None,
        intended_use: IntendedUseAmazonLocationServicePlacesApiOrStr | None = None,
        key: str | None = None,
        address_names_mode: AddressNamesModeAmazonLocationServicePlacesApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GeoPlacesGetPlaceResponse:
        """GetPlace finds a place by its unique ID. A PlaceId is returned by other place operations. For more
        information, see GetPlace in the Amazon Location Service Developer Guide.

        Args:
            place_id: The PlaceId of the place you wish to receive the information for.
            additional_features: A list of optional additional parameters such as time zone that can be requested for
                each result. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the TimeZone
                value.
            language: A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data
                for the result in the requested language, data will be returned in the default language for the entry.
                For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the following codes: en,
                id, km, lo, ms, my, pt, th, tl, vi, zh
            political_view: The alpha-2 or alpha-3 character code for the political view of a country. The political
                view applies to the results of the request to represent unresolved territorial claims through the point
                of view of the specified country. Not supported in ap-southeast-1 and ap-southeast-5 regions for
                GrabMaps customers.
            intended_use: Indicates if the query results will be persisted in customer infrastructure. Defaults to
                SingleUse (not stored). Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
                customers. When storing GetPlace responses, you must set this field to Storage to comply with the terms
                of service. These requests will be charged at a higher rate. Please review the user agreement and
                service pricing structure to determine the correct setting for your use case.
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            address_names_mode: Specifies how address names are returned. When set to Administrative, the service
                returns the official administrative names for address components. Administrative currently applies only
                to addresses in the United States.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``GeoPlacesValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_place_amazon_location_service_places_api(
                place_id,
                additional_features=additional_features,
                language=language,
                political_view=political_view,
                intended_use=intended_use,
                key=key,
                address_names_mode=address_names_mode,
                request_options=request_options,
            ),
        )

    async def list_place_indexes(
        self,
        *,
        body: PlacesV0ListIndexesRequest | PlacesV0ListIndexesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPlaceIndexesResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. ListPlaceIndexes is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Lists place index resources in your Amazon Web
        Services account.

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
        return unwrap(await self._with_raw_response.list_place_indexes(body=body, request_options=request_options))

    async def update_place_index(
        self,
        index_name: str,
        *,
        body: PlacesV0IndexesRequestUpdatePlaceIndex | PlacesV0IndexesRequestUpdatePlaceIndexDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePlaceIndexResponse:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. UpdatePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Updates the specified properties of a given
        place index resource.

        Args:
            index_name: The name of the place index resource to update.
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
            await self._with_raw_response.update_place_index(index_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPlacesWithRawResponse:
        return self._with_raw_response


class PlacesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_place_index(
        self,
        *,
        body: PlacesV0IndexesRequest | PlacesV0IndexesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePlaceIndexResponse, CreatePlaceIndexErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. CreatePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Creates a place index resource in your Amazon
        Web Services account. Use a place index resource to geocode addresses and other text queries by using the
        SearchPlaceIndexForText operation, and reverse geocode coordinates by using the SearchPlaceIndexForPosition
        operation, and enable autosuggestions by using the SearchPlaceIndexForSuggestions operation. If your applicat

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/places/v0/indexes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0IndexesRequest | PlacesV0IndexesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePlaceIndexResponse],
            error_mapper=create_place_index_error_mapper,
            request_options=request_options,
        )

    def delete_place_index(
        self, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePlaceIndexErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. DeletePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Deletes a place index resource from your Amazon
        Web Services account. This operation deletes the resource permanently.

        Args:
            index_name: The name of the place index resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/places/v0/indexes/{IndexName}"),
            path_params=[param[str]("IndexName", index_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_place_index_error_mapper,
            request_options=request_options,
        )

    def describe_place_index(
        self, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePlaceIndexResponse, DescribePlaceIndexErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. DescribePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Retrieves the place index resource details.

        Args:
            index_name: The name of the place index resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/places/v0/indexes/{IndexName}"),
            path_params=[param[str]("IndexName", index_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePlaceIndexResponse],
            error_mapper=describe_place_index_error_mapper,
            request_options=request_options,
        )

    def get_place(
        self,
        index_name: str,
        place_id: str,
        *,
        language: str | None = None,
        key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPlaceResponse, GetPlaceErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2
        GetPlace operation unless you require Grab data. This version of GetPlace is part of a previous Amazon Location
        Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). Version 2 of the GetPlace operation interoperates with the rest of the Places V2 API, while this
        version does not. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully
        supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Places V2 API Reference or the Developer Guide. Finds a place by its unique ID. A
        PlaceId is returned by other search operations. A PlaceId is valid only if all of the following are the same in
        the original search request and the call to GetPlace. Customer Amazon Web Services account Amazon Web Services
        Region Data provider specified in the place index resource If your Place index resource is configured

        Args:
            index_name: The name of the place index resource that you want to use for the search.
            place_id: The identifier of the place to find.
            language: The preferred language used to return results. The value must be a valid BCP 47 language tag, for
                example, en for English. This setting affects the languages used in the results, but not the results
                themselves. If no language is specified, or not supported for a particular result, the partner
                automatically chooses a language for the result. For an example, we'll use the Greek language. You
                search for a location around Athens, Greece, with the language parameter set to en. The city in the
                results will most likely be returned as Athens. If you set the language parameter to el, for Greek, then
                th
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/places/v0/indexes/{IndexName}/places/{PlaceId}"),
            path_params=[param[str]("IndexName", index_name), param[str]("PlaceId", place_id)],
            query_params=[param[str | None]("language", language), param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPlaceResponse],
            error_mapper=get_place_error_mapper,
            request_options=request_options,
        )

    def get_place_amazon_location_service_places_api(
        self,
        place_id: str,
        *,
        additional_features: list[AdditionalFeatureAmazonLocationServicePlacesApiOrStr] | None = None,
        language: str | None = None,
        political_view: str | None = None,
        intended_use: IntendedUseAmazonLocationServicePlacesApiOrStr | None = None,
        key: str | None = None,
        address_names_mode: AddressNamesModeAmazonLocationServicePlacesApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GeoPlacesGetPlaceResponse, GetPlaceAmazonLocationServicePlacesApiErrorBody]:
        """GetPlace finds a place by its unique ID. A PlaceId is returned by other place operations. For more
        information, see GetPlace in the Amazon Location Service Developer Guide.

        Args:
            place_id: The PlaceId of the place you wish to receive the information for.
            additional_features: A list of optional additional parameters such as time zone that can be requested for
                each result. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the TimeZone
                value.
            language: A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data
                for the result in the requested language, data will be returned in the default language for the entry.
                For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the following codes: en,
                id, km, lo, ms, my, pt, th, tl, vi, zh
            political_view: The alpha-2 or alpha-3 character code for the political view of a country. The political
                view applies to the results of the request to represent unresolved territorial claims through the point
                of view of the specified country. Not supported in ap-southeast-1 and ap-southeast-5 regions for
                GrabMaps customers.
            intended_use: Indicates if the query results will be persisted in customer infrastructure. Defaults to
                SingleUse (not stored). Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
                customers. When storing GetPlace responses, you must set this field to Storage to comply with the terms
                of service. These requests will be charged at a higher rate. Please review the user agreement and
                service pricing structure to determine the correct setting for your use case.
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            address_names_mode: Specifies how address names are returned. When set to Administrative, the service
                returns the official administrative names for address components. Administrative currently applies only
                to addresses in the United States.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/v2/place/{PlaceId}"),
            path_params=[param[str]("PlaceId", place_id)],
            query_params=[
                param[list[AdditionalFeatureAmazonLocationServicePlacesApiOrStr] | None](
                    "additional-features", additional_features
                ),
                param[str | None]("language", language),
                param[str | None]("political-view", political_view),
                param[IntendedUseAmazonLocationServicePlacesApiOrStr | None]("intended-use", intended_use),
                param[str | None]("key", key),
                param[AddressNamesModeAmazonLocationServicePlacesApiOrStr | None](
                    "address-names-mode", address_names_mode
                ),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GeoPlacesGetPlaceResponse],
            error_mapper=get_place_amazon_location_service_places_api_error_mapper,
            request_options=request_options,
        )

    def list_place_indexes(
        self,
        *,
        body: PlacesV0ListIndexesRequest | PlacesV0ListIndexesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPlaceIndexesResponse, ListPlaceIndexesErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. ListPlaceIndexes is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Lists place index resources in your Amazon Web
        Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/places/v0/list-indexes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0ListIndexesRequest | PlacesV0ListIndexesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPlaceIndexesResponse],
            error_mapper=list_place_indexes_error_mapper,
            request_options=request_options,
        )

    def update_place_index(
        self,
        index_name: str,
        *,
        body: PlacesV0IndexesRequestUpdatePlaceIndex | PlacesV0IndexesRequestUpdatePlaceIndexDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePlaceIndexResponse, UpdatePlaceIndexErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. UpdatePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Updates the specified properties of a given
        place index resource.

        Args:
            index_name: The name of the place index resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/places/v0/indexes/{IndexName}"),
            path_params=[param[str]("IndexName", index_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0IndexesRequestUpdatePlaceIndex | PlacesV0IndexesRequestUpdatePlaceIndexDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePlaceIndexResponse],
            error_mapper=update_place_index_error_mapper,
            request_options=request_options,
        )


class AsyncPlacesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_place_index(
        self,
        *,
        body: PlacesV0IndexesRequest | PlacesV0IndexesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePlaceIndexResponse, CreatePlaceIndexErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. CreatePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Creates a place index resource in your Amazon
        Web Services account. Use a place index resource to geocode addresses and other text queries by using the
        SearchPlaceIndexForText operation, and reverse geocode coordinates by using the SearchPlaceIndexForPosition
        operation, and enable autosuggestions by using the SearchPlaceIndexForSuggestions operation. If your applicat

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/places/v0/indexes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0IndexesRequest | PlacesV0IndexesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePlaceIndexResponse],
            error_mapper=create_place_index_error_mapper,
            request_options=request_options,
        )

    async def delete_place_index(
        self, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePlaceIndexErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. DeletePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Deletes a place index resource from your Amazon
        Web Services account. This operation deletes the resource permanently.

        Args:
            index_name: The name of the place index resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/places/v0/indexes/{IndexName}"),
            path_params=[param[str]("IndexName", index_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_place_index_error_mapper,
            request_options=request_options,
        )

    async def describe_place_index(
        self, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePlaceIndexResponse, DescribePlaceIndexErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. DescribePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Retrieves the place index resource details.

        Args:
            index_name: The name of the place index resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/places/v0/indexes/{IndexName}"),
            path_params=[param[str]("IndexName", index_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePlaceIndexResponse],
            error_mapper=describe_place_index_error_mapper,
            request_options=request_options,
        )

    async def get_place(
        self,
        index_name: str,
        place_id: str,
        *,
        language: str | None = None,
        key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPlaceResponse, GetPlaceErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the V2
        GetPlace operation unless you require Grab data. This version of GetPlace is part of a previous Amazon Location
        Service Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API
        (version 2). Version 2 of the GetPlace operation interoperates with the rest of the Places V2 API, while this
        version does not. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the
        Places API version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully
        supported in Places API version 2, we recommend you continue using API version 1 when using Grab. Start your
        version 2 API journey with the Places V2 API Reference or the Developer Guide. Finds a place by its unique ID. A
        PlaceId is returned by other search operations. A PlaceId is valid only if all of the following are the same in
        the original search request and the call to GetPlace. Customer Amazon Web Services account Amazon Web Services
        Region Data provider specified in the place index resource If your Place index resource is configured

        Args:
            index_name: The name of the place index resource that you want to use for the search.
            place_id: The identifier of the place to find.
            language: The preferred language used to return results. The value must be a valid BCP 47 language tag, for
                example, en for English. This setting affects the languages used in the results, but not the results
                themselves. If no language is specified, or not supported for a particular result, the partner
                automatically chooses a language for the result. For an example, we'll use the Greek language. You
                search for a location around Athens, Greece, with the language parameter set to en. The city in the
                results will most likely be returned as Athens. If you set the language parameter to el, for Greek, then
                th
            key: The optional API key to authorize the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/places/v0/indexes/{IndexName}/places/{PlaceId}"),
            path_params=[param[str]("IndexName", index_name), param[str]("PlaceId", place_id)],
            query_params=[param[str | None]("language", language), param[str | None]("key", key)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPlaceResponse],
            error_mapper=get_place_error_mapper,
            request_options=request_options,
        )

    async def get_place_amazon_location_service_places_api(
        self,
        place_id: str,
        *,
        additional_features: list[AdditionalFeatureAmazonLocationServicePlacesApiOrStr] | None = None,
        language: str | None = None,
        political_view: str | None = None,
        intended_use: IntendedUseAmazonLocationServicePlacesApiOrStr | None = None,
        key: str | None = None,
        address_names_mode: AddressNamesModeAmazonLocationServicePlacesApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GeoPlacesGetPlaceResponse, GetPlaceAmazonLocationServicePlacesApiErrorBody]:
        """GetPlace finds a place by its unique ID. A PlaceId is returned by other place operations. For more
        information, see GetPlace in the Amazon Location Service Developer Guide.

        Args:
            place_id: The PlaceId of the place you wish to receive the information for.
            additional_features: A list of optional additional parameters such as time zone that can be requested for
                each result. For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the TimeZone
                value.
            language: A list of BCP 47 compliant language codes for the results to be rendered in. If there is no data
                for the result in the requested language, data will be returned in the default language for the entry.
                For GrabMaps customers, ap-southeast-1 and ap-southeast-5 regions support only the following codes: en,
                id, km, lo, ms, my, pt, th, tl, vi, zh
            political_view: The alpha-2 or alpha-3 character code for the political view of a country. The political
                view applies to the results of the request to represent unresolved territorial claims through the point
                of view of the specified country. Not supported in ap-southeast-1 and ap-southeast-5 regions for
                GrabMaps customers.
            intended_use: Indicates if the query results will be persisted in customer infrastructure. Defaults to
                SingleUse (not stored). Not supported in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
                customers. When storing GetPlace responses, you must set this field to Storage to comply with the terms
                of service. These requests will be charged at a higher rate. Please review the user agreement and
                service pricing structure to determine the correct setting for your use case.
            key: Optional: The API key to be used for authorization. Either an API key or valid SigV4 signature must be
                provided when making a request.
            address_names_mode: Specifies how address names are returned. When set to Administrative, the service
                returns the official administrative names for address components. Administrative currently applies only
                to addresses in the United States.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/v2/place/{PlaceId}"),
            path_params=[param[str]("PlaceId", place_id)],
            query_params=[
                param[list[AdditionalFeatureAmazonLocationServicePlacesApiOrStr] | None](
                    "additional-features", additional_features
                ),
                param[str | None]("language", language),
                param[str | None]("political-view", political_view),
                param[IntendedUseAmazonLocationServicePlacesApiOrStr | None]("intended-use", intended_use),
                param[str | None]("key", key),
                param[AddressNamesModeAmazonLocationServicePlacesApiOrStr | None](
                    "address-names-mode", address_names_mode
                ),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GeoPlacesGetPlaceResponse],
            error_mapper=get_place_amazon_location_service_places_api_error_mapper,
            request_options=request_options,
        )

    async def list_place_indexes(
        self,
        *,
        body: PlacesV0ListIndexesRequest | PlacesV0ListIndexesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPlaceIndexesResponse, ListPlaceIndexesErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. ListPlaceIndexes is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Lists place index resources in your Amazon Web
        Services account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/places/v0/list-indexes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0ListIndexesRequest | PlacesV0ListIndexesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPlaceIndexesResponse],
            error_mapper=list_place_indexes_error_mapper,
            request_options=request_options,
        )

    async def update_place_index(
        self,
        index_name: str,
        *,
        body: PlacesV0IndexesRequestUpdatePlaceIndex | PlacesV0IndexesRequestUpdatePlaceIndexDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePlaceIndexResponse, UpdatePlaceIndexErrorBody]:
        """This operation is no longer current and may be deprecated in the future. We recommend you upgrade to the
        Places API V2 unless you require Grab data. UpdatePlaceIndex is part of a previous Amazon Location Service
        Places API (version 1) which has been superseded by a more intuitive, powerful, and complete API (version 2).
        The Places API version 2 has a simplified interface that can be used without creating or managing place index
        resources. If you are using an Amazon Web Services SDK or the Amazon Web Services CLI, note that the Places API
        version 2 is found under geo-places or geo_places, not under location. Since Grab is not yet fully supported in
        Places API version 2, we recommend you continue using API version 1 when using Grab. Start your version 2 API
        journey with the Places V2 API Reference or the Developer Guide. Updates the specified properties of a given
        place index resource.

        Args:
            index_name: The name of the place index resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/places/v0/indexes/{IndexName}"),
            path_params=[param[str]("IndexName", index_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PlacesV0IndexesRequestUpdatePlaceIndex | PlacesV0IndexesRequestUpdatePlaceIndexDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePlaceIndexResponse],
            error_mapper=update_place_index_error_mapper,
            request_options=request_options,
        )
