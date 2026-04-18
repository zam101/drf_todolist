from rest_framework import viewsets
from rest_framework.filters import SearchFilter #OrderingFilter
from .models import TodoItem
from .serializers import RegisterSerializer, TodoSerializer
from rest_framework.permissions import AllowAny
from rest_framework import generics


class TodoViewSet(viewsets.ModelViewSet):
    filter_backends = [SearchFilter]
    search_fields = ["name", "description"]
    #ordering_fields = ["created_at", "name"]
    
    serializer_class = TodoSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        return TodoItem.objects.filter(user=self.request.user).order_by("-created_at")

class RegisterView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer
