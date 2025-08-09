

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import TweetForm


def tweet_post(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your tweet has been posted successfully!')
            return redirect('tweet_post')
    else:
        form = TweetForm()

    return render(request, 'tweets/tweet_form.html', {'form': form})