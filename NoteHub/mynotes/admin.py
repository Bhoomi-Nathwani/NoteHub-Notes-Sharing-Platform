from django.contrib import admin
from . models import Note, NoteSharing

# Register your models here.
admin.site.register(Note)
admin.site.register(NoteSharing)
