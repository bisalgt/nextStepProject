from django.urls import path

from .views import courses, home, CourseDetailView



urlpatterns = [
    path('', home, name='home'),
    path('courses/', courses, name='courses'),
    path('course_detail/<int:id>/', CourseDetailView.as_view(), name='course_detail'),
]
