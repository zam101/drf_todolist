from rest_framework import viewsets
from rest_framework.filters import SearchFilter #OrderingFilter
from .models import TodoItem
from .serializers import TodoSerializer

class TodoViewSet(viewsets.ModelViewSet):
    queryset = TodoItem.objects.all().order_by("-created_at")
    filter_backends = [SearchFilter]
    search_fields = ["name", "description"]
    #ordering_fields = ["created_at", "name"]
    serializer_class = TodoSerializer

