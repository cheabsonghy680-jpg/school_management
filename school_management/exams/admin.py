from django.contrib import admin
from .models import Exam, Mark

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['name', 'school_class', 'exam_date', 'created_at']
    search_fields = ['name', 'school_class__class_name']
    list_filter = ['school_class', 'exam_date']

@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ['student', 'exam', 'subject', 'score', 'grade']
    search_fields = ['student__first_name', 'student__last_name', 'exam__name', 'subject']
    list_filter = ['exam', 'subject', 'grade']