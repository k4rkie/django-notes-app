from django.urls import path
from . import views


urlpatterns = [
    path('', views.notes, name="notes"),
    path('create/', views.create_note, name="create_note"),
    path('<int:note_id>/edit', views.edit_note, name="edit_note"),
    path('<int:note_id>/delete', views.delete_note, name="delete_note"),

]