from django.db import models

class Tweet(models.Model):
    content = models.TextField(max_length=280)
    image = models.ImageField(upload_to='tweets/images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True) # This is 'created_at', not 'updated_at'

    def __str__(self):
        return self.content[:50]