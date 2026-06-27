from django.db import models
from students.models import Student
from classes.models import SchoolClass

class Exam(models.Model):
    name       = models.CharField(max_length=100)
    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE)
    exam_date  = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

class Mark(models.Model):
    student  = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam     = models.ForeignKey(Exam, on_delete=models.CASCADE)
    subject  = models.CharField(max_length=100)
    score    = models.DecimalField(max_digits=5, decimal_places=2)
    grade    = models.CharField(max_length=5, blank=True)

