

from django.urls import path
from . import views

urlpatterns = [
    path('post/', views.tweet_post, name='tweet_post'),
]