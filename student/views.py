
# Create your views here.
from django.shortcuts import render
from .models import Student
from .form import StudentForm
from django.shortcuts import redirect# from django.http import HttpResponse
# Create your views here.
def home(request):
    student = Student.objects.all()
    return render(request,'student/home.html', {"students": student}) 

def add_student(request):
    print(request.method, 'llll')
    if request.method == "GET":
        student_form = StudentForm()
        return render(request,'student/create.html',{"student_form":student_form})
    else:
        print(request.POST)
        student_form = StudentForm(data=request.POST)
        if student_form.is_valid():
            student = student_form.save()
            return redirect('home')
        return render(request,'student/create.html',{"student_form":student_form})

def edit_student(request, pk):
    student = Student.objects.get(id=pk)
    if request.method == "GET":
        student_form = StudentForm(instance=student)
        return render(request,'student/edit.html',{"student_form":student_form, "student":student})

    student_form = StudentForm(data=request.POST, instance=student)
    if student_form.is_valid():
            student = student_form.save()
            # return redirect(request.path_info)
            return redirect('home')
    return render(request,'student/edit.html',{"student_form":student_form, "student":student})
def delete_student(request, pk):
    student = Student.objects.get(id=pk)
    student.delete()
    return redirect('home')