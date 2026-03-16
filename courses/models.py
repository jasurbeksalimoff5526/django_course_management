from django.db import models


class Course(models.Model):

    CATEGORY_CHOICES = [
        ("technology", "Technology"),
        ("design", "Design"),
        ("business", "Business"),
        ("language", "Language"),
        ("science", "Science"),
        ("personal", "Personal Development"),
    ]

    LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    instructor_name = models.CharField(max_length=150)
    instructor_email = models.EmailField(blank=True, null=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    duration_hours = models.IntegerField(blank=True, null=True)
    level = models.CharField(max_length=50, choices=LEVEL_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title