from django.urls import path
from .views import CourseListView, CourseDetailView, CourseCreateView

urlpatterns = [
    path('', CourseListView.as_view()),
    path('<int:pk>/', CourseDetailView.as_view()),
    path('', CourseListView.as_view()),
    path('create/', CourseCreateView.as_view()),
    path('<int:pk>/', CourseDetailView.as_view()),
]