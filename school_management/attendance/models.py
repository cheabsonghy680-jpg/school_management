from django.db import models
from students.models import Student

class Attendance(models.Model):
    STATUS = [('Present','Present'),('Absent','Absent'),('Late','Late')]
    student   = models.ForeignKey(Student, on_delete=models.CASCADE)
    date      = models.DateField()
    status    = models.CharField(max_length=10, choices=STATUS)
    note      = models.CharField(max_length=200, blank=True)

    class Meta:
        unique_together = ('student', 'date')
