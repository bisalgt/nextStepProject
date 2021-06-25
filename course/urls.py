from django.urls import path

from .views import courses, home, course_detail


urlpatterns = [
    path('', home, name='home'),
    path('courses/', courses, name='courses'),
    path('course_detail/', course_detail, name='course_detail'),
]
