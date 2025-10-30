from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_list_create, name='student_list_create'),
    path('students/<str:roll_no>/', views.student_list_create, name='student_update_delete'),
    path('students/total/', views.total_students, name='total_students'),
    path('students/name/<str:name>/', views.get_student_by_name, name='get_student_by_name'),
    path('students/city/<str:city>/', views.get_student_by_city, name='get_student_by_city'),
    path('students/active_count/', views.total_bca_students, name='BCA Student')


    # path('students/rollno/<str:roll_no>/', views.get_student_by_rollno, name='get_student_by_rollno'),
    # path('students/<str:roll_no>/', views.update_student, name='update_student'),
    # path('students/delete/<str:roll_no>/', views.delete_student, name='delete_student'),
]
