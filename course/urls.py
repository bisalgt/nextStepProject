from django.urls import path

from .views import CourseHomeView, CourseDetailView, CourseListView



urlpatterns = [
    path('', CourseHomeView.as_view(), name='home'),
    path('courses/', CourseListView.as_view(), name='courses'),
    path('course-detail/<int:id>/<slug:slug>/', CourseDetailView.as_view(), name='course_detail'),
]
