from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Task

class TaskTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="test", password="1234")
        self.client.login(username="test", password="1234")

    def test_create_task(self):
        url = reverse("task-list")
        data = {"title": "Task 1", "description": "desc"}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_tasks(self):
        Task.objects.create(title="T1", description="d1")
        url = reverse("task-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_update_task(self):
        task = Task.objects.create(title="T1", description="d1")
        url = reverse("task-detail", args=[task.id])
        response = self.client.patch(url, {"completed": True})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_task(self):
        task = Task.objects.create(title="T1", description="d1")
        url = reverse("task-detail", args=[task.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

# Create your tests here.
