from django.contrib import admin
from django.shortcuts import render

from .models import Course, Chapter, SubChapter
from .forms import SubChapterForm

class CourseAdmin(admin.ModelAdmin):

    prepopulated_fields = {"slug": ('title',)}




class SubChapterAdmin(admin.ModelAdmin):
    pass
    # add_form_template = 'add_form.html'
    # form = SubChapterForm
    # def add_view(self, request, form_url=None, extra_context= None):
    #     super().add_view(request, form_url=form_url, extra_context=extra_context)
    #     return render(request, 'home.html')

    # def formfield_for_foreignkey(self, db_field, request, **kwargs):
    #     if db_field.name == "":
    #         kwargs["queryset"] = Car.objects.filter(owner=request.user)
    #     return super().formfield_for_foreignkey(db_field, request, **kwargs)


admin.site.register(Course, CourseAdmin)
admin.site.register(Chapter)
admin.site.register(SubChapter, SubChapterAdmin)
