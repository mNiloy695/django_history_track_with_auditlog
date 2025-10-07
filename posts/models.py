from django.db import models
from auditlog.registry import auditlog
# Create your models here.

class PostModel(models.Model):
    title=models.CharField(max_length=100)
    content=models.CharField(max_length=200)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_created=True)
    
auditlog.register(PostModel)