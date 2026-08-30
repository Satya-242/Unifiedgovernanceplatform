from django.utils.translation import gettext_lazy as _
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from .models import (
    BusinessProfile,
    CitizenProfile,
    Role,
    User,
)
from .serializers import (
    BusinessProfileSerializer,
    CitizenProfileSerializer,
    LoginSerializer,
    RegisterSerializer,
    UserSerializer,
)


def _get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        "refresh": str(refresh),
        "access": str(refresh.access_token),
    }


class AuthViewSet(viewsets.GenericViewSet):
    permission_classes = [AllowAny]
    serializer_class = UserSerializer

    def get_permissions(self):
        if self.action in ["me", "profile", "logout"]:
            self.permission_classes = [IsAuthenticated]
        return super().get_permissions()

    def get_serializer_class(self):
        if self.action == "register":
            return RegisterSerializer
        elif self.action == "login":
            return LoginSerializer
        elif self.action == "profile":
            user = self.request.user
            if user.role == Role.CITIZEN:
                return CitizenProfileSerializer
            elif user.role == Role.BUSINESS_OWNER:
                return BusinessProfileSerializer
        return self.serializer_class

    @action(detail=False, methods=["post"])
    def register(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        tokens = _get_tokens_for_user(user)
        return Response(
            {
                "user": UserSerializer(user, context=self.get_serializer_context()).data,
                "access": tokens["access"],
                "refresh": tokens["refresh"],
            },
            status=status.HTTP_201_CREATED,
        )

    @action(detail=False, methods=["post"])
    def login(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        data["user"] = UserSerializer(
            data["user"], context=self.get_serializer_context()
        ).data
        return Response(data, status=status.HTTP_200_OK)

    @action(detail=False, methods=["post"])
    def logout(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
            return Response(
                {"detail": _("Successfully logged out.")},
                status=status.HTTP_200_OK,
            )
        except Exception:
            return Response(
                {"detail": _("Invalid or missing refresh token.")},
                status=status.HTTP_400_BAD_REQUEST,
            )

    @action(detail=False, methods=["get"])
    def me(self, request):
        serializer = UserSerializer(request.user, context=self.get_serializer_context())
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=False, methods=["get", "put", "patch"])
    def profile(self, request):
        user = request.user

        if user.role == Role.CITIZEN:
            profile, _ = CitizenProfile.objects.get_or_create(user=user)
        elif user.role == Role.BUSINESS_OWNER:
            profile, _ = BusinessProfile.objects.get_or_create(user=user)
        else:
            return Response(
                {"detail": _("No profile available for this role.")},
                status=status.HTTP_404_NOT_FOUND,
            )

        if request.method == "GET":
            serializer = self.get_serializer(profile)
            return Response(serializer.data, status=status.HTTP_200_OK)

        serializer = self.get_serializer(
            profile,
            data=request.data,
            partial=(request.method == "PATCH"),
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
