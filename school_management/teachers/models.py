from django.db import models

class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20, unique=True)
    name       = models.CharField(max_length=100)
    email      = models.EmailField(unique=True)
    phone      = models.CharField(max_length=15, blank=True)
    subject    = models.CharField(max_length=100)
    salary     = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    photo      = models.ImageField(upload_to='teachers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

