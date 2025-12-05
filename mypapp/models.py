from django.db import models

# Create your models here.

class Movie(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название')
    description = models.TextField()
    year = models.IntegerField()
    poster_url = models.URLField(max_length=500, blank=True, null=True, verbose_name='Ссылка на постер')
    
def __str__(self):
    return f"{self.title}({self.year})"
