from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework import status

from .serializers import RegisterSerializer,ProfileSerializer
from rest_framework.permissions import IsAuthenticated


from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdmin, IsDoctor, IsPatient


class RegisterView(APIView):

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():

            user = serializer.save()

            return Response(
                {
                    "message": "User registered successfully.",
                    "username": user.username,
                    "email": user.email,
                    "role": user.role
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class TestAuthView(APIView):
    permission_classes = [IsAuthenticated]
        

        

    def get(self, request):

        return Response({
            "message": "Authentication successful!",
            "username": request.user.username,
            "role": request.user.role
        })


class AdminDashboardView(APIView):

    permission_classes = [IsAdmin]

    def get(self, request):

        return Response({
            "message": "Welcome to Admin Dashboard",
            "role": request.user.role
        })


class DoctorDashboardView(APIView):

    permission_classes = [IsDoctor]

    def get(self, request):

        return Response({
            "message": "Welcome to Doctor Dashboard",
            "role": request.user.role
        })


class PatientDashboardView(APIView):

    permission_classes = [IsPatient]

    def get(self, request):

        return Response({
            "message": "Welcome to Patient Dashboard",
            "role": request.user.role
        })


class  ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        serializer = ProfileSerializer(user)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class ProfileUpdateView(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request):

        user = request.user

        serializer = ProfileSerializer(
            user,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response({
                "message": "Profile updated successfully!",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:
            refresh_token = request.data.get('refresh')

            if not refresh_token:
                return Response(
                    {"error": "Refresh token is required."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            token = RefreshToken(refresh_token)
            token.blacklist()

            return Response(
                {"message": "Logout successful!"},
                status=status.HTTP_200_OK
            )

        except Exception:
            return Response(
                {"error": "Invalid or expired refresh token."},
                status=status.HTTP_400_BAD_REQUEST
            )