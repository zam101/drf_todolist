from rest_framework import serializers
from .models import TodoItem

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TodoItem
        # we can do dields = "__all__"
        fields = ["id", "name", "description", "done"]
        read_only_fields = ["created_at"]

# we can split serializers for read and create ...
# class TodoCreateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = TodoItem
#         fields = ["name", "description"]


# class TodoReadSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = TodoItem
#         fields = ["id", "name", "description", "created_at", "done"]
