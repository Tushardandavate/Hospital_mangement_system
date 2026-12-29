from django.urls import path

from .views import RegisterView,TestAuthView

from .views import (
    RegisterView,
    TestAuthView,
    AdminDashboardView,
    DoctorDashboardView,
    PatientDashboardView,
    ProfileView,
    ProfileUpdateView,
    LogoutView,


)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [

    path('register/', RegisterView.as_view(), name='register'),

    path('login/', TokenObtainPairView.as_view(), name='login'),

    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    path('test-auth/', TestAuthView.as_view(), name='test_auth'),

    path('admin-dashboard/', AdminDashboardView.as_view()),

    path('doctor-dashboard/', DoctorDashboardView.as_view()),

    path('patient-dashboard/', PatientDashboardView.as_view()),

    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/update/',ProfileUpdateView.as_view(),name='profile_update'),
    path('logout/', LogoutView.as_view(), name='logout'),

]