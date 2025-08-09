
from django.contrib import admin
from .models import Tweet

class TweetAdmin(admin.ModelAdmin):

    list_display = ['content', 'image', 'created_at']
    list_filter = ['created_at']


admin.site.register(Tweet, TweetAdmin)