from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["title", "body"] 
        labels = {
            "title": "Note title",
            "body": "Write your note",
        }