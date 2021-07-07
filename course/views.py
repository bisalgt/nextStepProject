from django.http import request, JsonResponse
from django.shortcuts import redirect, render
from django.views import View
from django.views.generic.edit import DeleteView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import TemplateView

from .models import Chapter, Course, SubChapter
from .forms import CourseForm, ChapterForm, SubChapterForm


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


class CourseCreateView(LoginRequiredMixin, View):

    template_name = 'add_form.html'

    def get(self, request, *args, **kwargs):
        print('hereer')
        form = CourseForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request, *args, **kwargs):
        if request.is_ajax():
            print('ajaxedddd')
        form = CourseForm(request.POST, request.FILES)
        print('hrere', request.POST, request.FILES)
        print('---------------------------')
        print('---------------------------')
        if form.is_valid():
            form.save()
            return redirect('courses')
        return render(request, self.template_name, {'form': form})


class ChapterCreateView(LoginRequiredMixin, View):

    template_name = 'add_form.html'

    def get(self, request, *args, **kwargs):
        form = ChapterForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request, *args, **kwargs):
        form = ChapterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('courses')
        return render(request, self.template_name, {'form': form})


class SubChapterCreateView(LoginRequiredMixin, View):

    template_name = 'add_form.html'

    def get(self, request, *args, **kwargs):
        form0 = ChapterForm()
        form = SubChapterForm()
        if request.is_ajax():
            print("Ajaxeddd")
            course_id = request.GET.get('course_id')
            chapter = list(Chapter.objects.filter(course__id=course_id).values_list('id','title'))
            print(chapter)
            return JsonResponse(dict(chapter=chapter))
        return render(request, self.template_name, {'form': form, 'form0': form0})
    
    def post(self, request, *args, **kwargs):
        print(kwargs, args, request.POST)
        copied_query = request.POST.copy()
        copied_query.pop('course')
        print(copied_query)
        form = SubChapterForm(copied_query)
        print(form.is_valid(), form)
        if form.is_valid():
            print(form.cleaned_data)
            form.save()
            return redirect('courses')
        print(form.errors)
        return render(request, self.template_name, {'form': form})



class EditView(LoginRequiredMixin, View):

    template_name = 'add_form.html'
    
    def post(self, request, *args, **kwargs):
        print('----------------XXXXXXXXXXXXXXXXXXX--------------------------------')
        print(args, kwargs)
        print(request.POST)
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
                # if not title:
                #     print( 'no titleeee ----------------------------------')
                #     sub_chapter.delete()
                # else:
                sub_chapter.title = title
                sub_chapter.save()
                data = {'subchapter_id': subchapter_id}
                print(sub_chapter, '11111111111111111111111')
            elif chapter_id:
                chapter = Chapter.objects.get(id=chapter_id)
                chapter.title = title
                chapter.save()
                data = {'chapter_id': chapter_id}
                print(chapter, '2222222222222222222222')
            elif course_id:
                course = Course.objects.get(id=course_id)
                course.title = title
                course.save()
                data = {'course_id' : course_id}
                print(course, '33333333333333333333333')
            data['title'] = title
        return JsonResponse({'check': check, 'data': data})



class CourseUpdateView(LoginRequiredMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'update_course.html'

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     print(kwargs, context, self)
    #     context["course"] = Course.objects.get(id=kwargs["pk"])
    #     print(context)
    #     return context
    


class SubChapterDeleteView(LoginRequiredMixin, DeleteView):
    model = SubChapter
    template_name = 'delete_content.html'
    success_url = reverse_lazy('courses')

class ChapterDeleteView(LoginRequiredMixin, DeleteView):
    model = Chapter
    template_name = 'delete_content.html'
    success_url = reverse_lazy('courses')

class CourseDeleteView(LoginRequiredMixin, DeleteView):
    model = Course
    template_name = 'delete_content.html'
    success_url = reverse_lazy('courses')


class EditorialView(LoginRequiredMixin, TemplateView):
    template_name = "editor_site.html"
