from rest_framework import serializers

from .models import Todo

class TodoSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.email')

    class Meta:
        model = Todo
        fields = ['id', 'title', 'is_done', 'owner', 'created_at']
        read_only_fields = ['id', 'owner', 'created_at']
