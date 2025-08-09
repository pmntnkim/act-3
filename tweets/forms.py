

from django import forms
from .models import Tweet


class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={'placeholder': "What's happening?", 'rows': 4}),
        }

    def clean_content(self):
        content = self.cleaned_data.get('content')
        filtered_words = ['shit', 'fuck', 'bobo']


        for word in filtered_words:
            if word in content.lower():
                raise forms.ValidationError("This tweet contains a prohibited word.")

        return content