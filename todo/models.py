from django.db import models

class task(models.Model):
    title = models.CharField(max_length=1000)
    description = models.TextField()
    completed = models.BooleanField(default = False)