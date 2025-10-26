from django.urls import path
from .views import UserListCreateView

urlpatterns = [
    path('', UserListCreateView.as_view(), name='user-list-create'),
    path('login/', CustomAuthToken.as_view(), name='user-login'),
]