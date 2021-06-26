from django.contrib import admin

from .models import Course, Chapter, SubChapter

class CourseAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ('title',)}


admin.site.register(Course, CourseAdmin)
admin.site.register(Chapter)
admin.site.register(SubChapter)
