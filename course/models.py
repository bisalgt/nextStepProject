from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField()
    image = models.ImageField()

    def __str__(self):
        return self.title


class Chapter(models.Model):
    title = models.CharField(max_length=250)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


class SubChapter(models.Model):
    title = models.CharField(max_length=400)
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
