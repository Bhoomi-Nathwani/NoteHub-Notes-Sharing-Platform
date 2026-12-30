
from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse
from .models import Note, Subject, NoteDownload, NoteComment, NoteLike
from django.db.models import Count
from .forms import StudentRegistrationForm
from django.contrib.auth import login
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required


@login_required
def index(request):

    notes = Note.objects.all().order_by('-uploaded_at')

    my_notes = notes.filter(uploaded_by=request.user)

    User = get_user_model()
    students = User.objects.filter(
        is_active=True,
        is_staff=False,
        is_superuser=False
    ).order_by('username')

    return render(request, 'index.html', {
        'notes': notes,
        'total_all': notes.count(),
        'total_mine': my_notes.count(),
        'recent_notes': notes[:3],
        'students': students
    })

def explore(request):
    notes = Note.objects.all().order_by('-uploaded_at')
    subjects = Subject.objects.all().order_by('name')

    for note in notes:
        note.download_stats = list(
            NoteDownload.objects.filter(note=note)
            .values('student__username')
            .annotate(total=Count('id'))
            .order_by('student__username')
        )

        note.total_downloads = sum(
            item['total'] for item in note.download_stats
        )

    return render(request, 'explore.html', {
        'notes': notes,
        'subjects': subjects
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

    comments = NoteComment.objects.filter(
        note=note
    ).select_related('student').order_by('-created_at')

    total_likes = NoteLike.objects.filter(note=note).count()

    user_liked = NoteLike.objects.filter(
        note=note,
        student=request.user
    ).exists()

    return render(request, 'note-details.html', {
        'note': note,
        'comments': comments,
        'total_likes': total_likes,
        'user_liked': user_liked
    })


@login_required
def download_note(request, id):

    note = get_object_or_404(Note, id=id)

    if not note.pdf_file:
        return redirect('explore')

    NoteDownload.objects.create(
        note=note,
        student=request.user
    )

    return FileResponse(
        note.pdf_file.open('rb'),
        as_attachment=True,
        filename=note.pdf_file.name.split('/')[-1]
    )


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

@login_required
def student_profile(request, id):

    User = get_user_model()
    student = get_object_or_404(User, id=id)

    uploaded_notes = Note.objects.filter(
        uploaded_by=student
    ).order_by('-uploaded_at')

    downloaded_notes = NoteDownload.objects.filter(
        student=student
    ).select_related('note').order_by('-downloaded_at')

    return render(request, 'student-profile.html', {
        'student': student,
        'uploaded_notes': uploaded_notes,
        'downloaded_notes': downloaded_notes
    })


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

@login_required
def like_note(request, id):

    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        like = NoteLike.objects.filter(
            note=note,
            student=request.user
        )

        if like.exists():
            like.delete()
        else:
            NoteLike.objects.create(
                note=note,
                student=request.user
            )

    return redirect(f'/note-details/?id={note.id}')

@login_required
def add_comment(request, id):

    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        comment_text = request.POST.get('comment', '').strip()

        if comment_text:
            NoteComment.objects.create(
                note=note,
                student=request.user,
                comment=comment_text
            )

    return redirect(f'/note-details/?id={note.id}')