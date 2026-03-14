from django.urls import path
from .views import RegisterView, LoginView

urlpatterns = [
    path('register/', RegisterView.as_view()),  # /api/auth/register/
    path('login/',    LoginView.as_view()),      # /api/auth/login/
]