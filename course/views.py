from django.http import request
from django.shortcuts import render
from django.views import View

from .models import Course

def home(request):
    return render(request, 'home.html')


def courses(request):
    return render(request, 'courses.html')


class CourseDetailView(View):

    template_name = 'course_detail.html'

    def get(self, request, *args, **kwargs):
        id = kwargs['id']
        course = Course.objects.get(id=id)
        return render(request, self.template_name, {'course': course})
    

