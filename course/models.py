from django.db import models

class Instructor(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    instructors = models.ManyToManyField(Instructor, related_name='courses')

    def __str__(self):
        return self.title

class Module(models.Model):
    title = models.CharField(max_length=255)
    course = models.ForeignKey(Course, related_name='modules', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} ({self.course.title})"

class Lesson(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    module = models.ForeignKey(Module, related_name='lessons', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} ({self.module.title})"
