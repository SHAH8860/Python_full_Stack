
from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_list, name='student-list'),
    path('students/create/', views.student_create, name='student-create'),
    path('students/update/<int:pk>/', views.student_update, name='student_update'),
    path('students/dell/<int:pk>/', views.student_delete, name='student_delete'),
]