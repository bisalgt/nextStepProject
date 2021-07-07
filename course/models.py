from django.db import models
from django.urls import reverse, reverse_lazy

from datetime import timedelta

class Course(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField()
    duration = models.DurationField(default=timedelta(weeks=8))
    charge = models.IntegerField(default=8000)
    image = models.ImageField()
    registration_link = models.URLField()
    slug = models.SlugField()

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        print('Absolute url  ; ',{"id": self.id, "slug": self.slug})
        return reverse_lazy("course_detail", kwargs={"id": self.id, "slug": self.slug})

    
    def save(self, *args, **kwargs):
        self.slug = 'course-content-of-' + self.title.lower().replace('.', ' ').replace(' ', '-').replace('\\', ' ').replace('/', ' ')
        return super().save(*args, **kwargs)


class Chapter(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=250)

    def __str__(self):
        return self.title

    def get_edit_url(self):
        return reverse('edit_chapter', kwargs={"id": self.id})


class SubChapter(models.Model):
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    title = models.CharField(max_length=400)

    def __str__(self):
        return self.title
    
    def get_edit_url(self):
        return reverse('edit_subchapter', kwargs={"id": self.id})
