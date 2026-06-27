from django.contrib import admin
from .models import SchoolClass

@admin.register(SchoolClass)
class SchoolClassAdmin(admin.ModelAdmin):
    list_display = ['class_name', 'grade', 'room_number', 'teacher']
    search_fields = ['class_name', 'grade', 'room_number']
    list_filter = ['grade', 'teacher']