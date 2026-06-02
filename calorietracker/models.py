from django.db import models

class Founders(models.Model):
    name = models.CharField(max_length=100)
    profile_picture = models.ImageField(upload_to='founders/')
    bio = models.TextField()
    def __str__(self):
        return self.name