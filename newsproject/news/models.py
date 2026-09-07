from django.db import models

# Create your models here.
class Article(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    url = models.URLField(unique=True)
    bookmarked = models.BooleanField(default=False)