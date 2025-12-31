from django.db import models

class NewModel(models.Model):
    color = models.CharField(max_length=50)
