from django.shortcuts import render
from courses.models import Course
from students.models import Student

def home(request):

    context = {
        "course_count": Course.objects.count(),
        "student_count": Student.objects.count(),
    }

    return render(request, "home.html", context)