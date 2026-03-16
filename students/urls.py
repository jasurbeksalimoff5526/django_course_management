from django.urls import path
from . import views

urlpatterns = [
    path("", views.get_student),
    path("enroll/", views.student_enroll, name="student_enroll"),

]
