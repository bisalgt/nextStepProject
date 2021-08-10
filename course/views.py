from django.db.models import query
from django.http import request, JsonResponse
from django.shortcuts import redirect, render
from django.views import View
from django.views.generic.edit import DeleteView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy, reverse
from django.views.generic import TemplateView

from .models import Chapter, Course, SubChapter
from .forms import CourseForm, ChapterForm, SubChapterForm


class CourseDetailView(View):

    template_name = 'course_detail.html'

    def get(self, request, *args, **kwargs):
        id = kwargs['id']
        slug = kwargs['slug']
        # print(self, kwargs)
        course = Course.objects.filter(id=id).get(slug=slug)
        return render(request, self.template_name, {'course': course})
    

class CourseHomeView(View):

    template_name = 'home.html'

    def get(self, request, *args, **kwargs):
        courses = Course.objects.all()[:8]
        # print(courses[0].get_absolute_url())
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


class CourseCreateView(LoginRequiredMixin, View):

    template_name = 'add_form.html'

    def get(self, request, *args, **kwargs):
        form = CourseForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request, *args, **kwargs):
        if request.is_ajax():
            print('ajaxed')
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('courses')
        return render(request, self.template_name, {'form': form})


class ChapterCreateView(LoginRequiredMixin, View):

    template_name = 'add_chapter.html'

    def get(self, request, *args, **kwargs):
        form = ChapterForm()
        # print(form)
        return render(request, self.template_name, {'form': form})
    
    def post(self, request, *args, **kwargs):
        form = ChapterForm(request.POST)
        csrf_token = request.POST.get('csrfmiddlewaretoken')
        course = request.POST.get('course')
        print(request.POST)
        extra_title = list(request.POST.values())[3 :]
        if form.is_valid():
            form.save()
            if extra_title.__len__():
                data = {
                    "csrfmiddlewaretoken": csrf_token,
                    "course": course
                }
                for title in extra_title:
                    if data.get("title"):
                        del data["title"]
                    data["title"] = title
                    f = ChapterForm(data)
                    f.save()
            return redirect('courses')
        return render(request, self.template_name, {'form': form})


class SubChapterCreateView(LoginRequiredMixin, View):

    template_name = 'add_subchapter.html'

    def get(self, request, *args, **kwargs):
        form0 = ChapterForm()
        form = SubChapterForm()
        if request.is_ajax():
            course_id = request.GET.get('course_id')
            chapter = list(Chapter.objects.filter(course__id=course_id).values_list('id','title'))
            return JsonResponse(dict(chapter=chapter))
        return render(request, self.template_name, {'form': form, 'form0': form0})
    
    def post(self, request, *args, **kwargs):
        copied_query = request.POST.copy()
        copied_query.pop('course')
        form = SubChapterForm(copied_query)
        print(copied_query)
        csrf_token = request.POST.get('csrfmiddlewaretoken')
        chapter = request.POST.get('chapter')
        extra_title = list(request.POST.values())[4 :]
        if form.is_valid():
            form.save()
            if extra_title.__len__():
                data = {
                    "csrfmiddlewaretoken": csrf_token,
                    "chapter": chapter
                }
                for title in extra_title:
                    if data.get("title"):
                        del data["title"]
                    data["title"] = title
                    f = SubChapterForm(data)
                    f.save()
            return redirect('courses')
        return render(request, self.template_name, {'form': form})


class EditView(LoginRequiredMixin, View):

    template_name = 'add_form.html'
    
    def post(self, request, *args, **kwargs):
        title = None
        check=False
        if request.POST.get('newTitle'):
            check = True
            course_id = request.POST.get('courseId')
            chapter_id = request.POST.get('chapterId')
            subchapter_id = request.POST.get('subChapterId')
            title = request.POST.get('newTitle')
            if subchapter_id:
                sub_chapter = SubChapter.objects.get(id=subchapter_id)
                sub_chapter.title = title
                sub_chapter.save()
                data = {'subchapter_id': subchapter_id}
            elif chapter_id:
                chapter = Chapter.objects.get(id=chapter_id)
                chapter.title = title
                chapter.save()
                data = {'chapter_id': chapter_id}
            elif course_id:
                course = Course.objects.get(id=course_id)
                course.title = title
                course.save()
                data = {'course_id' : course_id}
            data['title'] = title
        return JsonResponse({'check': check, 'data': data})


class CourseUpdateView(LoginRequiredMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'update_course.html'


class SubChapterDeleteView(LoginRequiredMixin, DeleteView):
    model = SubChapter
    template_name = 'delete_content.html'
    success_url = reverse_lazy('courses')

    def get_success_url(self):
        id = self.get_object().chapter.course.id
        slug = self.get_object().chapter.course.slug
        return reverse('course_detail', kwargs={'id': id, 'slug': slug})

class ChapterDeleteView(LoginRequiredMixin, DeleteView):
    model = Chapter
    template_name = 'delete_content.html'
    success_url = reverse_lazy('courses')

    def get_success_url(self):
        id = self.get_object().course.id
        slug = self.get_object().course.slug
        return reverse('course_detail', kwargs={'id': id, 'slug': slug})


class CourseDeleteView(LoginRequiredMixin, DeleteView):
    model = Course
    template_name = 'delete_content.html'
    success_url = reverse_lazy('courses')


class EditorialView(LoginRequiredMixin, TemplateView):
    template_name = "editor_site.html"

