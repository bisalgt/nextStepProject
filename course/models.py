from django.db import models

from datetime import timedelta

class Course(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField()
    duration = models.DurationField(default=timedelta(weeks=8))
    charge = models.IntegerField(default=8000)
    image = models.ImageField()

    def __str__(self):
        return self.title


class Chapter(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=250)

    def __str__(self):
        return self.title


class SubChapter(models.Model):
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)
    title = models.CharField(max_length=400)

    def __str__(self):
        return self.title
