from django import forms
from .models import Video

class VideoForm(froms.ModelFrom):
    class Meta:
        model = Video
        fields = ('matn', 'video')
