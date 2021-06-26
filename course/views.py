from django.http import request
from django.shortcuts import render
from django.views import View

from .models import Course


class CourseDetailView(View):

    template_name = 'course_detail.html'

    def get(self, request, *args, **kwargs):
        id = kwargs['id']
        slug = kwargs['slug']
        print(id, slug)
        course = Course.objects.filter(id=id).get(slug=slug)
        return render(request, self.template_name, {'course': course})
    

class CourseHomeView(View):

    template_name = 'home.html'

    def get(self, request, *args, **kwargs):
        courses = Course.objects.all()[:8]
        return render(request, self.template_name, {'courses': courses})


class CourseListView(View):

    template_name = 'courses.html'

    def get(self, request, *args, **kwargs):
        courses = Course.objects.all()
        return render(request, self.template_name, {'courses': courses})


class ContactUsView(View):
    
    template_name = 'contactus.html'

    def get(self, request, *args, **kwargs):
        return render(request, self.template_name)
