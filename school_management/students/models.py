from django.db import models
from classes.models import SchoolClass

class Student(models.Model):
    GENDER_CHOICES = [('M','Male'),('F','Female'),('O','Other')]
    student_id   = models.CharField(max_length=20, unique=True)
    first_name   = models.CharField(max_length=100)
    last_name    = models.CharField(max_length=100)
    gender       = models.CharField(max_length=1, choices=GENDER_CHOICES)
    date_of_birth= models.DateField()
    email        = models.EmailField(unique=True)
    phone        = models.CharField(max_length=15, blank=True)
    address      = models.TextField(blank=True)
    school_class = models.ForeignKey(SchoolClass, on_delete=models.SET_NULL,
                       null=True, related_name='students')
    photo        = models.ImageField(upload_to='students/', blank=True, null=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
