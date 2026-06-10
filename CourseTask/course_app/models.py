from django.db import models

class CourseModel(models.Model):
    title = models.CharField(max_length=100, null=True)
    mark = models.PositiveIntegerField(null=True)

    dpt = [
        ('CSE', 'CSE'),
        ('EEE', 'EEE'),
    ]

    department = models.CharField(choices=dpt, max_length=100, null=True)
    course_image = models.ImageField(upload_to='media/img',null=True)
    start_date = models.DateField(null=True)