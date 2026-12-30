
from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', views.index, name='index'),
    path('explore/', views.explore, name='explore'),
    path('my-notes/', views.my_notes, name='my-notes'),
    path('note-details/', views.note_details, name='note-details'),
    path('upload/', views.upload, name='upload'),
    path('download-note/<int:id>/', views.download_note, name='download-note'),
    path('edit-note/<int:id>/', views.edit_note, name='edit-note'),
    path('delete-note/<int:id>/', views.delete_note, name='delete-note'),
    path('register/', views.register, name='register'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('student-profile/<int:id>/', views.student_profile, name='student-profile'),
    path('like-note/<int:id>/', views.like_note, name='like-note'),
    path('add-comment/<int:id>/', views.add_comment, name='add-comment'),
]
