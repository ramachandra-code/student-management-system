from django.urls import path
from . import views

urlpatterns = [

    # Student List
    path('', views.student_list, name='student_list'),

    # Add Student
    path('add/', views.add_student, name='add_student'),

    # Edit Student
    path('edit/<int:student_id>/', views.edit_student, name='edit_student'),

    # Delete Student
    path('delete/<int:student_id>/', views.delete_student, name='delete_student'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Login
    path('login/', views.user_login, name='login'),

    # Logout
    path('logout/', views.logout_view, name='logout'),

]