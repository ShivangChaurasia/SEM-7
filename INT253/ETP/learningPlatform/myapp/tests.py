from django.contrib.auth.models import User
from django.test import TestCase

from .models import Course, Enrollment, Lesson


class CourseViewTests(TestCase):
    def test_average_completion_view(self):
        student_1 = User.objects.create_user(username='alice', password='pw')
        student_2 = User.objects.create_user(username='bob', password='pw')
        course = Course.objects.create(coursename='Django 101')
        Lesson.objects.create(course=course, lessonname='Intro')

        empty_response = self.client.get(f'/course/{course.id}/average/')
        self.assertEqual(empty_response.status_code, 200)
        self.assertContains(empty_response, 'Django 101 - Average Completion: 0%')

        Enrollment.objects.create(
            course=course, student=student_1, completion_percentage=80.0
        )
        Enrollment.objects.create(
            course=course, student=student_2, completion_percentage=50.0
        )

        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Django 101 - Average Completion: 65%')

        detail_response = self.client.get(f'/course/{course.id}/average/')
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'Django 101 - Average Completion: 65%')
