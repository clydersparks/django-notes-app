from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from .models import Note
from .forms import NoteForm

@login_required(login_url='login')
def home(request):
    notes = Note.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'home.html', {'notes':notes})

@login_required
def notes_details(request, id):
    note = get_object_or_404(Note, id=id, user=request.user)
    return render(request, 'note_details.html', {'note':note})

@login_required
def add_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect('home')

    else:
        form = NoteForm()

    return render(request, 'add_note.html', {'form':form})

@login_required
def edit_note(request, id):
    note = get_object_or_404(Note, id=id)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm(instance=note)
    return render(request, 'edit.html', {'form':form})

@login_required
def delete_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.delete()
    return redirect('home')