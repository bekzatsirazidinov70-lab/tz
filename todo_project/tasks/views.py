from django.shortcuts import render
from rest_framework import generics, permissions
from .models import Task
from .serializers import TaskSerializer
from .pagination import TaskPagination

class TaskListCreateView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    pagination_class = TaskPagination
    permission_classes = [permissions.AllowAny]


    def get_queryset(self):
        queryset = Task.objects.all()
        completed = self.request.query_params.get('completed')

        if completed is not None:
            queryset = queryset.filter(completed=(completed.lower() == "true"))

        return queryset


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [permissions.AllowAny]


# Create your views here.

