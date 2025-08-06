from django.urls import path
from .views import CurrentUserView, UserRegistrationView

urlpatterns = [
    path("register/", UserRegistrationView.as_view(), name="user-register"),
    path("me/", CurrentUserView.as_view(), name="user-me"),
]
