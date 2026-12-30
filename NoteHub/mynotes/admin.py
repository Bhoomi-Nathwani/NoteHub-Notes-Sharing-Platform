from django.contrib import admin
from .models import (
    Note,
    NoteSharing,
    Subject,
    NoteFile,
    NoteDownload,
    NoteComment,
    NoteLike
)

admin.site.register(Note)
admin.site.register(NoteSharing)
admin.site.register(Subject)
admin.site.register(NoteFile)
admin.site.register(NoteDownload)
admin.site.register(NoteComment)
admin.site.register(NoteLike)