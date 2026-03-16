from django.shortcuts import render
from .models import Student
from courses.models import Course


def get_student(request):
    students = Student.objects.all()
    return render(request, 'students.html', context={"students":students})


from django.shortcuts import redirect, get_object_or_404
from .models import Student
from courses.models import Course


def student_enroll(request):

    if request.method == "POST":

        course = get_object_or_404(
            Course,
            id=request.POST.get("course_id")
        )

        Student.objects.create(
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            age=request.POST.get("age"),
            level=request.POST.get("level"),
            enrolled_course=course,
            status="active"
        )

    return redirect("/")