from django.contrib import admin
from .models import Teacher

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['teacher_id', 'name', 'email', 'subject', 'salary']
    search_fields = ['name', 'teacher_id', 'email', 'subject']
    list_filter = ['subject']