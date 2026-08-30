from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.utils.translation import gettext_lazy as _
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from .models import (
    BusinessProfile,
    CitizenProfile,
    Role,
    User,
)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "role",
            "phone",
            "municipality",
            "is_verified",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "is_verified", "created_at", "updated_at"]


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    access = serializers.CharField(read_only=True)
    refresh = serializers.CharField(read_only=True)
    user = UserSerializer(read_only=True)

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        if email and password:
            try:
                user_obj = User.objects.get(email=email)
            except User.DoesNotExist:
                raise serializers.ValidationError(
                    _("Invalid credentials."),
                    code="authorization",
                )

            user = authenticate(
                request=self.context.get("request"),
                username=user_obj.username,
                password=password,
            )

            if not user:
                raise serializers.ValidationError(
                    _("Invalid credentials."),
                    code="authorization",
                )
        else:
            raise serializers.ValidationError(
                _("Must include 'email' and 'password'."),
                code="authorization",
            )

        refresh = RefreshToken.for_user(user)

        return {
            "email": email,
            "password": password,
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": user,
        }


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password2 = serializers.CharField(write_only=True)
    access = serializers.CharField(read_only=True)
    refresh = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password",
            "password2",
            "role",
            "phone",
            "municipality",
            "access",
            "refresh",
        ]

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                _("A user with this email already exists.")
            )
        return value

    def validate_password(self, value):
        try:
            validate_password(value)
        except DjangoValidationError as e:
            raise serializers.ValidationError(list(e.messages))
        return value

    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError(
                {"password2": _("Passwords do not match.")}
            )
        return attrs

    def validate_role(self, value):
        allowed_roles = [Role.CITIZEN, Role.BUSINESS_OWNER]
        if value not in allowed_roles:
            raise serializers.ValidationError(
                _("Invalid role for self-registration.")
            )
        return value

    def create(self, validated_data):
        validated_data.pop("password2")
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()

        refresh = RefreshToken.for_user(user)
        user.access = str(refresh.access_token)
        user.refresh = str(refresh)

        return user


class CitizenRegisterSerializer(serializers.Serializer):
    """
    Dedicated serializer for US-C01 Citizen Registration.
    Auto-assigns CITIZEN role. Creates User + CitizenProfile atomically.
    Collects only the fields required for the academic prototype.
    """

    first_name = serializers.CharField(max_length=100, required=True)
    last_name = serializers.CharField(max_length=100, required=True)
    email = serializers.EmailField(required=True)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True)
    address = serializers.CharField(required=True)
    municipality = serializers.IntegerField(required=False, allow_null=True)
    password = serializers.CharField(write_only=True, required=True)
    password2 = serializers.CharField(write_only=True, required=True)

    access = serializers.CharField(read_only=True)
    refresh = serializers.CharField(read_only=True)
    user = UserSerializer(read_only=True)

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                _("A citizen with this email is already registered.")
            )
        return value

    def validate_password(self, value):
        errors = []
        if len(value) < 8:
            errors.append(_("Password must be at least 8 characters long."))
        if not any(c.isalpha() for c in value):
            errors.append(_("Password must contain at least one letter."))
        if not any(c.isdigit() for c in value):
            errors.append(_("Password must contain at least one number."))
        first_name = self.initial_data.get("first_name", "")
        last_name = self.initial_data.get("last_name", "")
        email = self.initial_data.get("email", "")
        low = value.lower()
        if (
            first_name and first_name.lower() in low
            or last_name and last_name.lower() in low
            or email and email.split("@")[0].lower() in low
        ):
            errors.append(_("Password cannot contain your name or email."))
        try:
            validate_password(value)
        except DjangoValidationError as e:
            errors.extend(list(e.messages))
        if errors:
            raise serializers.ValidationError(errors)
        return value

    def validate(self, attrs):
        if attrs.get("password") != attrs.get("password2"):
            raise serializers.ValidationError(
                {"password2": _("Passwords do not match.")}
            )
        if not attrs.get("first_name", "").strip():
            raise serializers.ValidationError(
                {"first_name": _("First name is required.")}
            )
        if not attrs.get("last_name", "").strip():
            raise serializers.ValidationError(
                {"last_name": _("Last name is required.")}
            )
        if not attrs.get("address", "").strip():
            raise serializers.ValidationError(
                {"address": _("Address is required.")}
            )
        return attrs

    def create(self, validated_data):
        password = validated_data.pop("password")
        validated_data.pop("password2")
        first_name = validated_data.pop("first_name").strip()
        last_name = validated_data.pop("last_name").strip()
        address = validated_data.pop("address").strip()
        email = validated_data.get("email")

        username_base = f"{first_name.lower()}.{last_name.lower()}"
        username = username_base.replace(" ", ".")
        counter = 1
        while User.objects.filter(username=username).exists():
            username = f"{username_base.replace(' ', '.')}{counter}"
            counter += 1

        user = User(
            username=username,
            email=email,
            role=Role.CITIZEN,
            phone=validated_data.get("phone", ""),
            municipality_id=validated_data.get("municipality"),
            is_verified=False,
        )
        user.first_name = first_name
        user.last_name = last_name
        user.set_password(password)
        user.save()

        CitizenProfile.objects.create(
            user=user,
            first_name=first_name,
            last_name=last_name,
            address=address,
            ward_id=None,
        )

        refresh = RefreshToken.for_user(user)

        return {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "phone": validated_data.get("phone", ""),
            "address": address,
            "municipality": validated_data.get("municipality"),
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": user,
        }


class CitizenProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CitizenProfile
        fields = [
            "id",
            "user",
            "first_name",
            "last_name",
            "date_of_birth",
            "gender",
            "address",
            "ward",
            "national_id",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]


class BusinessProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessProfile
        fields = [
            "id",
            "user",
            "business_name",
            "registration_no",
            "business_type",
            "registered_address",
            "ward",
            "tax_id",
            "contact_person",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]
