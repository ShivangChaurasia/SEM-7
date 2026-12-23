from django.contrib.auth.models import User
from django.db import models


class Course(models.Model):
    coursename = models.CharField(max_length=200)


class Lesson(models.Model):
    lessonname = models.CharField(max_length=200)
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name='lessons'
    )


class Enrollment(models.Model):
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name='enrollments'
    )
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='enrollments'
    )
    completion_percentage = models.FloatField(default=0.0)
    status = models.CharField(max_length=20, default='active')
