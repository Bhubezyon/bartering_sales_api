from rest_framework import generics
from sales.models import Post
from .serializers import PostSerializer
from .models import Message
from .serializers import MessageSerializer

class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

class MessageListCreateView(generics.ListCreateAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer