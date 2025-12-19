
from django.urls import path
from .views import SignupAPIView, LoginAPIView, UserProfileAPIView

urlpatterns = [
    path("signup/", SignupAPIView.as_view()),
    path("login/", LoginAPIView.as_view()),
    path("profile/", UserProfileAPIView.as_view()),
]
