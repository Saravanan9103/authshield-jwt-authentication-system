from django.contrib.auth.models import User
from rest_framework import serializers

from django.contrib.auth import authenticate 
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User

        fields = [
            "username",
            "email",
            "password",
        ]

    def validate_email(self, value):

        if User.objects.filter(
            email=value
        ).exists():

            raise serializers.ValidationError(
                "Email already exists."
            )

        return value

    def create(self, validated_data):

        return User.objects.create_user(
            **validated_data
        )
        
# Login 
class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()

    password = serializers.CharField(
        write_only=True
    )

    def validate(self, data):

        user = authenticate(
            username=data["username"],
            password=data["password"]
        )

        if not user:

            raise serializers.ValidationError(
                "Invalid credentials"
            )

        refresh = RefreshToken.for_user(
            user
        )

        return {
            "access": str(
                refresh.access_token
            ),
            "refresh": str(
                refresh
            )
        }
        
#Profile
class ProfileSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = [
            "id",
            "username",
            "email",
        ]

        read_only_fields = [
            "id"
        ]
        
        
class LogoutSerializer(
    serializers.Serializer
):

    refresh = serializers.CharField()

    def save(self):

        refresh_token = (
            self.validated_data[
                "refresh"
            ]
        )

        token = RefreshToken(
            refresh_token
        )

        token.blacklist()
        
        