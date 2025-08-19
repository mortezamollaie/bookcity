from django.urls import path
from .views import UserRegisterView, UserLoginView, CheckUserView

app_name = 'accounts'

urlpatterns = [
    path('register', UserRegisterView.as_view(), name='register'),
    path('login', UserLoginView.as_view(), name='login'),
    path('check-user', CheckUserView.as_view(), name='check-user'),
]