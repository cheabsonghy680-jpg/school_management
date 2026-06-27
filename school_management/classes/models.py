from django.db import models

class SchoolClass(models.Model):
    class_name  = models.CharField(max_length=50)
    grade       = models.CharField(max_length=20)
    room_number = models.CharField(max_length=20, blank=True)
    teacher     = models.ForeignKey(
        'teachers.Teacher', on_delete=models.SET_NULL,
        null=True, related_name='classes')

    def __str__(self):
        return f'{self.grade} - {self.class_name}'
