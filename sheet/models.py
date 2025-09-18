from django.db import models
from django.contrib.auth.models import User

class CreateFile(models.Model):
    owner=models.ForeignKey(to=User, on_delete=models.CASCADE)
    name=models.CharField(max_length=120)
    description=models.CharField(max_length=255)
    create_at=models.DateTimeField(auto_now_add=True)