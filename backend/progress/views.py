from rest_framework import generics, permissions
from django.utils import timezone
from .models import Progress
from .serializers import ProgressSerializer

class ProgressCreateUpdateView(generics.CreateAPIView):
    serializer_class = ProgressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user,
            completed=True,
            completed_at=timezone.now()
        )


class ProgressListView(generics.ListAPIView):
    serializer_class = ProgressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Progress.objects.filter(user=self.request.user)