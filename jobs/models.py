from django.db import models
from accounts.models import EmployerProfile


class Job(models.Model):
    employer = models.ForeignKey(
        EmployerProfile,
        on_delete=models.CASCADE,
        related_name='jobs'
    )
    title = models.CharField(max_length=150)
    description = models.TextField()
    salary = models.CharField(max_length=100, blank=True)  # می‌تونی بعداً دو فیلد min/max کنی
    benefits = models.TextField(blank=True)
    required_skills = models.TextField()
    location = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
