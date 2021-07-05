from django import forms
from django.db import models

from .models import Course, Chapter, SubChapter



class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = ['title', 'description', 'duration', 'charge', 'image', 'registration_link']



class ChapterForm(forms.ModelForm):

    class Meta:
        model = Chapter
        fields = '__all__'


class SubChapterForm(forms.ModelForm):
    # def __init__(self,course_id=None,*args,**kwargs):
    #     super ().__init__(*args,**kwargs)
    #     # if course_id:
    #     #     print('here')
    #     #     self.fields['chapter'].queryset = Chapter.objects.filter(course__id=course_id)
    #     #     print(self.fields['chapter'].queryset)

    class Meta:
        model = SubChapter
        fields = '__all__'