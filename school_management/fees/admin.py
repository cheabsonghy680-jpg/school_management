from django.contrib import admin
from .models import Fee

@admin.register(Fee)
class FeeAdmin(admin.ModelAdmin):
    list_display = ['student', 'amount', 'due_date', 'payment_date', 'status']
    search_fields = ['student__first_name', 'student__last_name', 'student__student_id', 'description']
    list_filter = ['status', 'due_date']