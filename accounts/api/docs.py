from drf_spectacular.utils import OpenApiResponse, extend_schema, extend_schema_view
from rest_framework import serializers

from .serializers import UserSerializer


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


class LogoutSerializer(serializers.Serializer):
    message = serializers.CharField()


register = extend_schema_view(
    post=extend_schema(
        summary="Register an account",
        auth=[],
        request=UserSerializer,
        responses={200: UserSerializer, 400: OpenApiResponse(description="Invalid account data.")},
    )
)
login = extend_schema_view(
    post=extend_schema(
        summary="Sign in",
        auth=[],
        request=LoginSerializer,
        responses={
            200: OpenApiResponse(description="Sets access_token and refresh_token cookies."),
            403: OpenApiResponse(description="Unknown email or incorrect password."),
        },
    )
)
logout = extend_schema_view(
    post=extend_schema(
        summary="Clear both authentication cookies",
        auth=[],
        request=None,
        responses={200: LogoutSerializer},
    )
)
user = extend_schema_view(
    get=extend_schema(
        summary="Get your account and renew the access cookie",
        auth=[{"refresh_token": []}],
        responses={
            200: UserSerializer,
            403: OpenApiResponse(description="Missing or invalid refresh cookie."),
        },
    )
)
