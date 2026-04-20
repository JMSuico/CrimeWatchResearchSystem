"""
CrimeWatch — CrimeView
Endpoints: GET/POST /api/crime-records/ | GET/PUT/DELETE /api/crime-records/{id}/
Permission: IsOfficer (read + create own) | IsAdmin (all operations)
POST: IdempotencyMixin — prevents duplicate incident records.
Calls: CrimeService → triggers full encoding pipeline.
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema, OpenApiParameter

from Helpers.idempotency import IdempotencyMixin
from Helpers.permissions import IsOfficer
from Services.Implementations.CrimeService import CrimeService
from API.Serializers.CrimeSerializer import CrimeSerializer


class CrimeListCreateView(IdempotencyMixin, APIView):
    """List crime records or create new incident (idempotent)."""
    permission_classes = [IsOfficer]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.crime_service = CrimeService()

    @extend_schema(summary="List crime records", responses={200: CrimeSerializer(many=True)})
    def get(self, request):
        """GET /api/crime-records/ — list crimes with optional filters."""
        filters = dict(request.query_params)
        crimes = self.crime_service.get_crimes(filters)
        serializer = CrimeSerializer(crimes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create a crime record",
        description="Submit new crime incident. Requires Idempotency-Key header. Triggers full encoding pipeline.",
        request=CrimeSerializer,
        responses={201: CrimeSerializer, 400: 'Validation error', 409: 'Duplicate request'},
        parameters=[OpenApiParameter(name='Idempotency-Key', location='header', required=True)]
    )
    def post(self, request):
        """POST /api/crime-records/ — create incident (idempotent)."""
        # Step 1: Check idempotency
        idempotency_key = request.headers.get('Idempotency-Key')
        cached = self.check_idempotency_key(idempotency_key)
        if cached:
            return Response(
                {'detail': 'Duplicate request detected.', 'cached_response': cached['response'],
                 'idempotency_key': str(idempotency_key)},
                status=status.HTTP_409_CONFLICT
            )

        # Step 2: Validate input via Serializer
        serializer = CrimeSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Step 3: Delegate to service (full pipeline)
        try:
            crime_data = serializer.validated_data
            crime_data['officer'] = request.user
            crime = self.crime_service.report_crime(crime_data)
            response_data = CrimeSerializer(crime).data

            # Step 4: Store idempotency key
            self.store_idempotency_key(idempotency_key, response_data, 201)

            return Response(response_data, status=status.HTTP_201_CREATED)

        except ValueError as e:
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class CrimeDetailView(APIView):
    """Get, update, or delete a specific crime record."""
    permission_classes = [IsOfficer]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.crime_service = CrimeService()

    @extend_schema(summary="Get crime record by ID", responses={200: CrimeSerializer})
    def get(self, request, crime_id):
        """GET /api/crime-records/{id}/ — get crime detail."""
        try:
            crime = self.crime_service.get_crime(crime_id)
            return Response(CrimeSerializer(crime).data, status=status.HTTP_200_OK)
        except Exception:
            return Response({'detail': 'Crime record not found.'}, status=status.HTTP_404_NOT_FOUND)

    @extend_schema(summary="Update crime record", request=CrimeSerializer, responses={200: CrimeSerializer})
    def put(self, request, crime_id):
        """PUT /api/crime-records/{id}/ — update crime record."""
        try:
            crime = self.crime_service.update_crime(crime_id, request.data)
            return Response(CrimeSerializer(crime).data, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(summary="Delete crime record", responses={204: None})
    def delete(self, request, crime_id):
        """DELETE /api/crime-records/{id}/ — delete crime record."""
        try:
            self.crime_service.crime_repository.delete(crime_id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Exception:
            return Response({'detail': 'Crime record not found.'}, status=status.HTTP_404_NOT_FOUND)
