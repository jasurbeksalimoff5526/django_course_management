from django.db import models
from courses.models import Course

class Student(models.Model):

    LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    STATUS_CHOICES = [
        ("active", "Active"),
        ("graduated", "Graduated"),
        ("inactive", "Inactive"),
    ]

    full_name = models.CharField(max_length=150)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20)
    age = models.IntegerField()
    level = models.CharField(max_length=50, choices=LEVEL_CHOICES)
    enrolled_course = models.ForeignKey(Course, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)
    enrolled_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name