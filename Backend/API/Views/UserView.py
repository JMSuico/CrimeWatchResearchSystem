"""
CrimeWatch — UserView
Endpoints: GET/POST /api/users/ | GET/PUT/DELETE /api/users/{id}/
           POST /api/auth/login | POST /api/auth/logout | GET /api/auth/me
Permission: IsAdmin (create/update/delete) | IsOfficer (read own)
POST: uses IdempotencyMixin — duplicate requests return cached response.
Calls: UserService (NEVER UserRepository directly)
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from drf_spectacular.utils import extend_schema, OpenApiParameter

from Helpers.idempotency import IdempotencyMixin
from Helpers.permissions import IsAdmin, IsOfficer
from Helpers.authentication import generate_tokens, verify_credentials
from Helpers.redirect import get_login_success_response
from Services.Implementations.UserService import UserService
from API.Serializers.UserSerializer import UserSerializer, LoginSerializer


class UserListCreateView(IdempotencyMixin, APIView):
    """List all users (ADMIN) or create a new user (ADMIN + idempotent)."""
    permission_classes = [IsAdmin]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.user_service = UserService()

    @extend_schema(summary="List all users", responses={200: UserSerializer(many=True)})
    def get(self, request):
        """GET /api/users/ — list all users."""
        users = self.user_service.get_users()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create a new user",
        request=UserSerializer,
        responses={201: UserSerializer, 400: 'Validation error', 409: 'Duplicate request'},
        parameters=[OpenApiParameter(name='Idempotency-Key', location='header', required=True)]
    )
    def post(self, request):
        """POST /api/users/ — create user (idempotent)."""
        # Step 1: Check idempotency
        idempotency_key = request.headers.get('Idempotency-Key')
        cached = self.check_idempotency_key(idempotency_key)
        if cached:
            return Response(
                {'detail': 'Duplicate request detected.', 'cached_response': cached['response'],
                 'idempotency_key': str(idempotency_key)},
                status=status.HTTP_409_CONFLICT
            )

        # Step 2: Validate
        serializer = UserSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Step 3: Create
        try:
            user = self.user_service.create_user(serializer.validated_data)
            response_data = UserSerializer(user).data
            self.store_idempotency_key(idempotency_key, response_data, 201)
            return Response(response_data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class UserDetailView(APIView):
    """Get, update, or delete a specific user."""
    permission_classes = [IsAdmin]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.user_service = UserService()

    @extend_schema(summary="Get user by ID", responses={200: UserSerializer})
    def get(self, request, user_id):
        """GET /api/users/{id}/ — get user detail."""
        try:
            user = self.user_service.get_user(user_id)
            return Response(UserSerializer(user).data, status=status.HTTP_200_OK)
        except Exception:
            return Response({'detail': 'User not found.'}, status=status.HTTP_404_NOT_FOUND)

    @extend_schema(summary="Update user", request=UserSerializer, responses={200: UserSerializer})
    def put(self, request, user_id):
        """PUT /api/users/{id}/ — update user."""
        try:
            user = self.user_service.update_user(user_id, request.data)
            return Response(UserSerializer(user).data, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(summary="Delete user", responses={204: None})
    def delete(self, request, user_id):
        """DELETE /api/users/{id}/ — delete user."""
        try:
            self.user_service.delete_user(user_id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Exception:
            return Response({'detail': 'User not found.'}, status=status.HTTP_404_NOT_FOUND)


class LoginView(IdempotencyMixin, APIView):
    """POST /api/auth/login — authenticate user and return JWT tokens."""
    permission_classes = [AllowAny]

    @extend_schema(summary="Login", request=LoginSerializer, responses={200: 'JWT tokens'})
    def post(self, request):
        """Authenticate and return access + refresh tokens."""
        serializer = LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        user = verify_credentials(
            serializer.validated_data['username'],
            serializer.validated_data['password'],
        )

        if user is None:
            return Response(
                {'detail': 'Invalid username or password.'},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        tokens = generate_tokens(user)
        redirect_info = get_login_success_response(user.role)

        return Response({
            **tokens,
            **redirect_info,
        }, status=status.HTTP_200_OK)


class LogoutView(APIView):
    """POST /api/auth/logout — blacklist refresh token."""
    permission_classes = [IsAuthenticated]

    @extend_schema(summary="Logout", responses={200: 'Logged out'})
    def post(self, request):
        """Blacklist the refresh token."""
        try:
            from rest_framework_simplejwt.tokens import RefreshToken
            refresh_token = request.data.get('refresh')
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
            return Response({'detail': 'Successfully logged out.'}, status=status.HTTP_200_OK)
        except Exception:
            return Response({'detail': 'Logout failed.'}, status=status.HTTP_400_BAD_REQUEST)


class CurrentUserView(APIView):
    """GET /api/auth/me — return current authenticated user."""
    permission_classes = [IsAuthenticated]

    @extend_schema(summary="Get current user", responses={200: UserSerializer})
    def get(self, request):
        """Return the currently authenticated user's data."""
        return Response(UserSerializer(request.user).data, status=status.HTTP_200_OK)
