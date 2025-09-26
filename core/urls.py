from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('notes/<int:id>/', views.notes_details, name='notes_detail'),
    path('add/', views.add_note, name='add_note'),
    path('edit/<int:id>/',views.edit_note, name='edit'),
    path('delete/<int:id>/', views.delete_note, name='delete')
]