
from django.shortcuts import render, redirect, get_object_or_404
from .models import Note
from .forms import StudentRegistrationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required


@login_required
def index(request):

    notes = Note.objects.all().order_by('-uploaded_at')

    my_notes = notes.filter(uploaded_by=request.user)

    return render(request, 'index.html', {
        'notes': notes,
        'total_all': notes.count(),
        'total_mine': my_notes.count(),
        'recent_notes': notes[:3]
    })


def explore(request):
    notes = Note.objects.all().order_by('-uploaded_at')

    return render(request, 'explore.html', {
        'notes': notes
    })


@login_required
def my_notes(request):

    notes = Note.objects.filter(
        uploaded_by=request.user
    ).order_by('-uploaded_at')

    return render(request, 'my-notes.html', {
        'notes': notes
    })


def note_details(request):
    note_id = request.GET.get('id')
    note = get_object_or_404(Note, id=note_id)

    return render(request, 'note-details.html', {
        'note': note
    })



@login_required
def upload(request):

    if request.method == 'POST':
        Note.objects.create(
            title=request.POST.get('title'),
            subject=request.POST.get('subject'),
            description=request.POST.get('desc'),
            pdf_file=request.FILES.get('pdf'),
            uploaded_by=request.user
        )

        return redirect('my-notes')

    return render(request, 'upload.html')


def edit_note(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        note.title = request.POST.get('title')
        note.subject = request.POST.get('subject')
        note.description = request.POST.get('desc')
        note.save()

        return redirect('my-notes')


def delete_note(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        note.delete()

    return redirect('my-notes')


def register(request):

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            return redirect('login')

    else:
        form = StudentRegistrationForm()

    return render(request, 'register.html', {
        'form': form
    })
