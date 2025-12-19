# from rest_framework import serializers
# from .models import User

# class UserSignupSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)

#     class Meta:
#         model = User
#         fields = ["id", "fullName", "email", "phone", "password"]

#     def create(self, validated_data):
#         return User.objects.create_user(**validated_data)


# class UserLoginSerializer(serializers.Serializer):
#     email = serializers.EmailField()
#     password = serializers.CharField()


# class UserProfileSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = [
#             "fullName",
#             "email",
#             "phone",
#             "address",
#             "emergency_contact",
#             "profile_pic",
#         ]
#         read_only_fields = ["email"]



from rest_framework import serializers
from .models import User
import re


class UserSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "fullName", "email", "phone", "password"]

    # ✅ NAME VALIDATION (NO NUMBERS, NO SPECIAL CHARS)
    def validate_fullName(self, value):
        if not re.match(r"^[A-Za-z ]+$", value):
            raise serializers.ValidationError(
                "Full name must contain only letters and spaces"
            )
        return value.strip()

    # ✅ PHONE VALIDATION (EXACTLY 10 DIGITS)
    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain only digits"
            )
        if len(value) != 10:
            raise serializers.ValidationError(
                "Phone number must be exactly 10 digits"
            )
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "fullName",
            "email",
            "phone",
            "address",
            "emergency_contact",
            "profile_pic",
        ]
        read_only_fields = ["email"]
