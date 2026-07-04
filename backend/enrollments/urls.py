from django.urls import path
from .views import EnrollCourseView, MyEnrollmentsView, ProgressUpdateView

urlpatterns = [
    path('enroll/', EnrollCourseView.as_view()),
    path('my-courses/', MyEnrollmentsView.as_view()),
    path('progress/<int:pk>/', ProgressUpdateView.as_view()),
]