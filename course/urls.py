from django.urls import path

from .views import CourseHomeView, CourseDetailView, CourseListView, ContactUsView, \
    CourseCreateView, ChapterCreateView, SubChapterCreateView, CourseEditView




urlpatterns = [
    path('', CourseHomeView.as_view(), name='home'),
    path('courses/', CourseListView.as_view(), name='courses'),
    path('course-detail/<int:id>/<slug:slug>/', CourseDetailView.as_view(), name='course_detail'),
    path('contact-us/', ContactUsView.as_view(), name='contact_us'),
    path('create-course/', CourseCreateView.as_view(), name='add-course'),
    path('create-chapter/', ChapterCreateView.as_view(), name='add-chapter'),
    path('create-subchapter/', SubChapterCreateView.as_view(), name='add-subchapter'),
    path('edit-course/<int:id>/<slug:slug>/', CourseEditView.as_view(), name='edit-course'),
]
