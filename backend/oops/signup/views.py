
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.authentication import SessionAuthentication

from django.contrib.auth import authenticate, login

from .serializers import (
    UserSignupSerializer,
    UserLoginSerializer,
    UserProfileSerializer,
)

# ======================================================
# 🔥 CUSTOM AUTH CLASS (DISABLE CSRF)
# ======================================================
class CsrfExemptSessionAuthentication(SessionAuthentication):
    def enforce_csrf(self, request):
        return  # ✅ disable CSRF check


# ======================================================
# SIGNUP (NO CSRF, NO LOGIN REQUIRED)
# ======================================================
class SignupAPIView(APIView):
    authentication_classes = []      # 🔥 disables CSRF
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserSignupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Signup successful"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ======================================================
# LOGIN (NO CSRF, SESSION CREATED)
# ======================================================
class LoginAPIView(APIView):
    authentication_classes = []      # 🔥 disables CSRF
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        email = serializer.validated_data["email"]
        password = serializer.validated_data["password"]

        user = authenticate(request, email=email, password=password)

        if user is None:
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # 🔥 CREATE SESSION
        login(request, user)

        return Response(
            {
                "message": "Login successful",
                "user": {
                    "id": user.id,
                    "fullName": user.fullName,
                    "email": user.email,
                    "phone": user.phone,
                }
            },
            status=status.HTTP_200_OK
        )


# ======================================================
# PROFILE (LOGIN REQUIRED, NO CSRF)
# ======================================================
class UserProfileAPIView(APIView):
    authentication_classes = [CsrfExemptSessionAuthentication]
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request):
        serializer = UserProfileSerializer(
            request.user,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

