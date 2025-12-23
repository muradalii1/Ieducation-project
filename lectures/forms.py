from django import forms

from .models import Comment, Lecture


class LectureForm(forms.ModelForm):
    class Meta:
        model = Lecture
        fields = ("title", "description", "file")


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("text",)
        widgets = {"text": forms.Textarea(attrs={"rows": 3})}
