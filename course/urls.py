from os import name
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .views import ChapterDeleteView, CourseDeleteView, CourseHomeView, CourseDetailView, CourseListView, ContactUsView, \
    CourseCreateView, ChapterCreateView, SubChapterCreateView, EditView, CourseUpdateView, SubChapterDeleteView, \
        ChapterDeleteView, EditorialView






urlpatterns = [
    path('', CourseHomeView.as_view(), name='home'),
    path('courses/', CourseListView.as_view(), name='courses'),
    path('course-detail/<int:id>/<slug:slug>/', CourseDetailView.as_view(), name='course_detail'),
    path('contact-us/', ContactUsView.as_view(), name='contact_us'),
    path('create-course/', CourseCreateView.as_view(), name='add-course'),
    path('create-chapter/', ChapterCreateView.as_view(), name='add-chapter'),
    path('create-subchapter/', SubChapterCreateView.as_view(), name='add-subchapter'),
    path('edit/', EditView.as_view(), name='edit'),  
    path('course-detail/<int:id>/<slug:slug>/update/', CourseUpdateView.as_view(), name='course_edit'),
    path('accounts-login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('accounts-logout/', LogoutView.as_view(), name='logout'),
    path('sub-chapter/<int:pk>/delete/', SubChapterDeleteView.as_view(), name='sub_chapter_delete'),
    path('chapter/<int:pk>/delete/', ChapterDeleteView.as_view(), name='chapter_delete'),
    path('course/<int:pk>/delete/', CourseDeleteView.as_view(), name='course_delete'),
    path('edit-site/',EditorialView.as_view(), name='edit_site')
]
