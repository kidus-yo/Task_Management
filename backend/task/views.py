from rest_framework.generics import ListCreateAPIView

from .models import Task, Category
from .serializers import TaskSerializer

class TaskCreateView(ListCreateAPIView):
    serializer_class= TaskSerializer
    queryset= Category.objects.all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

# Create your views here.
