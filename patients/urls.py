from django.urls import path
from .views import CreatePatientView,PatientProfileView,UpdatePatientProfileView

urlpatterns = [
    path('create/', CreatePatientView.as_view(), name='create_patient'),
    path('profile/', PatientProfileView.as_view(), name='patient_profile'),
    path('profile/update/',UpdatePatientProfileView.as_view(),name='update_patient_profile'),
]