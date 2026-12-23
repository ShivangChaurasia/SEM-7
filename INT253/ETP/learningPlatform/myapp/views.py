from django.http import HttpResponse
from django.shortcuts import get_object_or_404

from .models import Course, Enrollment


def average(course):
    enrollments = Enrollment.objects.filter(course=course)
    total_completion = 0
    total_enrollments = 0
    for e in enrollments:
        total_completion += e.completion_percentage
        total_enrollments += 1

    if total_enrollments == 0:
        return 0
    return round(total_completion / total_enrollments)


def courseCompletion(course):
    avg_completion = average(course)
    return f"{course.coursename} - Average Completion: {avg_completion}%"


def courseDisplay(request, course_id=None):
    if course_id is not None:
        course = get_object_or_404(Course, id=course_id)
        return HttpResponse(courseCompletion(course))

    courses = Course.objects.all()
    if not courses.exists():
        return HttpResponse("No courses found.")

    lines = [courseCompletion(course) for course in courses]
    return HttpResponse("<br>".join(lines))
