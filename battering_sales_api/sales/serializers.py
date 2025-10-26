from rest_framework import serializers
from sales.models import Sale

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = ['id', 'username', 'email']