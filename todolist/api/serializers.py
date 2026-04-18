from rest_framework import serializers
from .models import TodoItem, User

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TodoItem
        # we can do dields = "__all__"
        fields = ["id", "name", "description", "done", "user", "created_at"]
        read_only_fields = ["created_at", 'user']

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "password"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

# we can split serializers for read and create ...
# class TodoCreateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = TodoItem
#         fields = ["name", "description"]


# class TodoReadSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = TodoItem
#         fields = ["id", "name", "description", "created_at", "done"]
