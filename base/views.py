from django.shortcuts import render, redirect
from .models import Note
from .forms import NoteForm


def notes(request):
    if request.user.is_authenticated:
        notes = Note.objects.filter(owner=request.user).order_by("-date_updated")
    else:
        notes = Note.objects.none() 
    return render(request, 'base/notes.html', {"notes": notes})


def create_note(request):

    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.owner = request.user
            note.save()
            return redirect("notes")
    else:
        form = NoteForm()
 
    return render(request, 'base/create_note.html', {"form": form})


def edit_note(request, note_id):
    note = Note.objects.get(id=note_id)
    if request.method == "GET":
        form = NoteForm(instance=note)
    else:
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("notes")
    return render(request, 'base/edit_note.html', {"form": form})


def delete_note(request, note_id):
    note = Note.objects.get(id=note_id)
    if request.method == "POST":
        note.delete()
        return redirect("notes")
    return render(request, 'base/delete_note.html', {"note": note})