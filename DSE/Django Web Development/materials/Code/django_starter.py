from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default="Active")
    attendance_percent = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

