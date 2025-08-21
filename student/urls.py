from django.urls import path
from .views import home, add_student, edit_student, delete_student
# from student import views

urlpatterns = [
    path('', home, name='home'),
    path('add-student', add_student, name="add-student"),
    path('edit-student/<int:pk>/', edit_student, name="edit-student"),
    path('delete-student/<int:pk>/', delete_student, name="delete-student"),

]