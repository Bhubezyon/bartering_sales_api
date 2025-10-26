from django.urls import path
from .views import PostListCreateView, MessageListCreateView

urlpatterns = [
    path('post/', PostListCreateView.as_view(), name='post-list-create'),
    path('messages/', MessageListCreateView.as_view(), name='message-list-create'),
]
