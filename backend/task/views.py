from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated

from .models import Task, Category
from .serializers import TaskSerializer, CategorySerializer

class TaskCreateView(ListCreateAPIView):
    serializer_class= TaskSerializer
    def get_queryset(self):
        return Task.objects.filter(user= self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class TaskDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class= TaskSerializer
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

class CategoryCreateView(ListCreateAPIView):
    serializer_class= CategorySerializer
    permission_classes= [IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user= self.request.user)

class CategoryDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class=CategorySerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(user= self.request.user)

# Create your views here.
