
from django.db import models
from django.conf import settings


# Notes Table
class Note(models.Model):
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)

    subject_ref = models.ForeignKey(
        'Subject',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='notes'
    )

    description = models.TextField()
    pdf_file = models.FileField(upload_to='notes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='uploaded_notes'
    )

    def __str__(self):
        return self.title


# Note Sharing Table
class NoteSharing(models.Model):
    note = models.ForeignKey(
        Note,
        on_delete=models.CASCADE,
        related_name='shares'
    )

    receiver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='received_notes'
    )

    shared_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['note', 'receiver'],
                name='unique_note_receiver'
            )
        ]

    def __str__(self):
        return f"{self.note.title} shared with {self.receiver.username}"


# Subject Table
class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


# Note File Table
class NoteFile(models.Model):
    note = models.OneToOneField(
        Note,
        on_delete=models.CASCADE,
        related_name='note_file'
    )

    pdf_file = models.FileField(upload_to='notes/')

    def __str__(self):
        return f"{self.note.title} - PDF"


# Note Download Table
class NoteDownload(models.Model):
    note = models.ForeignKey(
        Note,
        on_delete=models.CASCADE,
        related_name='downloads'
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='note_downloads'
    )

    downloaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} downloaded {self.note.title}"

 # Note Comment Table
class NoteComment(models.Model):
    note = models.ForeignKey(
        Note,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='note_comments'
    )

    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.note.title}"


# Note Like Table
class NoteLike(models.Model):
    note = models.ForeignKey(
        Note,
        on_delete=models.CASCADE,
        related_name='likes'
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='note_likes'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['note', 'student'],
                name='unique_note_student_like'
            )
        ]

    def __str__(self):
        return f"{self.student.username} liked {self.note.title}"
