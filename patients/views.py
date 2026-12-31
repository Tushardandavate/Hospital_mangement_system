from django.shortcuts import render
from .models import Patient

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .serializers import PatientSerializer



class CreatePatientView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request):
        serializer = PatientSerializer(data=request.data)


        if serializer.is_valid():
            serializer.save(user=request.user)

            return Response({
                "message":"Patient Profile created successfully",
                "data":serializer.data
            },status = status.HTTP_201_CREATED)

        return Response(
            serializer.errors,
            status = status.HTTP_400_BAD_REQUEST
        )

class PatientProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):

        try:
            patient = request.user.patient_profile

            serializer = PatientSerializer(patient)

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )
        except Patient.DoesNotExist:
            return Response(
                {"error":"Patient Profile not found."},
                status=status.HTTP_404_NOT_FOUND
            )



class UpdatePatientProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request):

        try:
            patient = request.user.patient_profile

            serializer = PatientSerializer(
                patient,
                data=request.data,
                partial=True
            )

            if serializer.is_valid():

                serializer.save()

                return Response({
                    "message": "Patient profile updated successfully!",
                    "data": serializer.data
                }, status=status.HTTP_200_OK)

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        except Patient.DoesNotExist:

            return Response(
                {"error": "Patient profile not found."},
                status=status.HTTP_404_NOT_FOUND
            )        