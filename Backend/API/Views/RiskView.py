"""
CrimeWatch — RiskView
Endpoints:
  GET  /api/risk/scores/           → all RiskScore records
  GET  /api/risk/scores/{area}/    → specific area
  GET  /api/risk/heatmap/          → heatmap data points
  GET  /api/risk/predictions/      → forecasted hotspots
  POST /api/risk/predictions/run/  → trigger prediction run (idempotent)
Permission: IsOfficer (all risk endpoints readable)
Calls: RiskService (NEVER Repository directly)
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema, OpenApiParameter

from Helpers.idempotency import IdempotencyMixin
from Helpers.permissions import IsOfficer
from Services.Implementations.RiskService import RiskService


class RiskScoreListView(APIView):
    """GET /api/risk/scores/ — all risk scores."""
    permission_classes = [IsOfficer]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.risk_service = RiskService()

    @extend_schema(summary="List all risk scores")
    def get(self, request):
        """Return all risk scores."""
        data = self.risk_service.get_heatmap_data()
        return Response(data, status=status.HTTP_200_OK)


class RiskScoreDetailView(APIView):
    """GET /api/risk/scores/{area}/ — risk score for specific area."""
    permission_classes = [IsOfficer]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.risk_service = RiskService()

    @extend_schema(summary="Get risk score for specific area")
    def get(self, request, area):
        """Return risk score for a barangay."""
        data = self.risk_service.get_heatmap_data()
        area_data = [d for d in data if d['area'].lower() == area.lower()]
        if not area_data:
            return Response({'detail': f'No risk data for area: {area}'}, status=status.HTTP_404_NOT_FOUND)
        return Response(area_data[0], status=status.HTTP_200_OK)


class HeatmapView(APIView):
    """GET /api/risk/heatmap/ — heatmap data points."""
    permission_classes = [IsOfficer]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.risk_service = RiskService()

    @extend_schema(summary="Get heatmap data points")
    def get(self, request):
        """Return all risk scores formatted for heatmap rendering."""
        data = self.risk_service.get_heatmap_data()
        return Response(data, status=status.HTTP_200_OK)


class PredictionListView(APIView):
    """GET /api/risk/predictions/ — forecasted hotspots."""
    permission_classes = [IsOfficer]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.risk_service = RiskService()

    @extend_schema(summary="Get hotspot predictions")
    def get(self, request):
        """Return current prediction results."""
        time_window = int(request.query_params.get('time_window', 7))
        data = self.risk_service.run_predictions(time_window_days=time_window)
        return Response(data, status=status.HTTP_200_OK)


class PredictionRunView(IdempotencyMixin, APIView):
    """POST /api/risk/predictions/run/ — trigger prediction run (idempotent)."""
    permission_classes = [IsOfficer]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.risk_service = RiskService()

    @extend_schema(
        summary="Trigger prediction run",
        parameters=[OpenApiParameter(name='Idempotency-Key', location='header', required=True)]
    )
    def post(self, request):
        """Run prediction model and return results."""
        idempotency_key = request.headers.get('Idempotency-Key')
        cached = self.check_idempotency_key(idempotency_key)
        if cached:
            return Response(
                {'detail': 'Duplicate request.', 'cached_response': cached['response']},
                status=status.HTTP_409_CONFLICT
            )

        time_window = int(request.data.get('time_window', 7))
        data = self.risk_service.run_predictions(time_window_days=time_window)
        self.store_idempotency_key(idempotency_key, data, 200)
        return Response(data, status=status.HTTP_200_OK)


class TemporalPatternsView(APIView):
    """GET /api/analytics/temporal/ — peak hours, day-of-week, seasonal."""
    permission_classes = [IsOfficer]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.risk_service = RiskService()

    @extend_schema(summary="Get temporal crime patterns")
    def get(self, request):
        """Return peak hours, day-of-week, and seasonal patterns."""
        data = self.risk_service.detect_temporal_patterns()
        return Response(data, status=status.HTTP_200_OK)
