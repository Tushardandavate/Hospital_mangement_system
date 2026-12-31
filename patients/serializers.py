from rest_framework import serializers


from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient

        fields = [
            'id',
            'user',
            'date_of_birth',
            'gender',
            'blood_group',
            'address',
            'emergency_contact',
            'medical_history',
            'created_at',
            'updated_at'
        ]

        read_only_fields = ['id', 'user', 'created_at', 'updated_at']   