from django.urls import path
from . import views

urlpatterns = [
    path("", views.course_info),
    path("info/<int:id>/", views.course_detail, name="course_detail"),

]



