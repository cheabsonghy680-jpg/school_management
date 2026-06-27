from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id','first_name','last_name','school_class','email']
    search_fields = ['first_name','last_name','student_id']
    list_filter  = ['school_class', 'gender']
