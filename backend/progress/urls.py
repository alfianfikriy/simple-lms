from django.urls import path
from .views import ProgressCreateUpdateView, ProgressListView

urlpatterns = [
    path('', ProgressListView.as_view()),
    path('complete/', ProgressCreateUpdateView.as_view()),
]