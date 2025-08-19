from django.urls import path
from .views import UserRegisterView, UserLoginView, CheckUserView, LogoutUserView

app_name = 'accounts'

urlpatterns = [
    path('register', UserRegisterView.as_view(), name='register'),
    path('login', UserLoginView.as_view(), name='login'),
    path('check-user', CheckUserView.as_view(), name='check-user'),
    path('logout', LogoutUserView.as_view(), name='logout'),
]