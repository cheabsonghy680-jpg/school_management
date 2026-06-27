from django.db import models
from students.models import Student

class Fee(models.Model):
    STATUS = [('Paid','Paid'),('Pending','Pending'),('Waived','Waived')]
    student      = models.ForeignKey(Student, on_delete=models.CASCADE)
    amount       = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField(null=True, blank=True)
    due_date     = models.DateField()
    status       = models.CharField(max_length=10, choices=STATUS, default='Pending')
    description  = models.CharField(max_length=200, blank=True)

