from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'date', 'status', 'note']
    # Using double underscores to search across the ForeignKey relationship
    search_fields = ['student__first_name', 'student__last_name', 'student__student_id']
    list_filter = ['date', 'status']