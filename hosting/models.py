from django.db import models

class StoredFile(models.Model):
    name = models.CharField(max_length=500, primary_key=True)
    content = models.BinaryField()
    created_at = models.DateTimeField(auto_now_add=True)
