from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    def __str__(self): return self.user.username

class Post(models.Model):
    NW = 'NW'
    AR = 'AR'
    TYPES = [(NW, 'Новость'), (AR, 'Статья')]
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    post_type = models.CharField(max_length=2, choices=TYPES, default=NW)
    created_at = models.DateTimeField(auto_now_add=True)
    title = models.CharField(max_length=255)
    text = models.TextField()

    def get_absolute_url(self): return reverse('post_detail', args=[str(self.id)])
