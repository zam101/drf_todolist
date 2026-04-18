from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class TodoItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="todos")
    name = models.CharField(max_length=60, blank=False, null=False)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    done= models.BooleanField(default=True)

    def __str__(self) :
        return f"name: #{self.name} , done = #{self.done}"
