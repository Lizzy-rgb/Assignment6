from django.db import models


class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_number = models.CharField(max_length=20)
    course_title = models.CharField(max_length=200)
    course_description = models.TextField()
    credits = models.IntegerField()
    instructor = models.CharField(max_length=100)
    start_date = models.DateField()

    def __str__(self):
        return f"{self.course_number} - {self.course_title}"
