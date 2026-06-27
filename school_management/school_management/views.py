from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from students.models import Student
from teachers.models import Teacher
from classes.models import SchoolClass
from fees.models import Fee
from attendance.models import Attendance
from django.db.models import Sum
from django.utils import timezone

@login_required
def dashboard(request):
    today = timezone.now().date()
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_classes  = SchoolClass.objects.count()
    
    # Calculate fees by their actual status in the database
    total_fees = Fee.objects.filter(status='Paid').aggregate(Sum('amount'))['amount__sum'] or 0
    total_pending_fees = Fee.objects.filter(status='Pending').aggregate(Sum('amount'))['amount__sum'] or 0
    total_waived_fees = Fee.objects.filter(status='Waived').aggregate(Sum('amount'))['amount__sum'] or 0
    
    today_present = Attendance.objects.filter(
        date=today, status='Present').count()
    recent_students = Student.objects.order_by('-created_at')[:5]

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_classes': total_classes,
        'total_fees': total_fees,
        'total_pending_fees': total_pending_fees, # <--- Added
        'total_waived_fees': total_waived_fees,   # <--- Added
        'today_present': today_present,
        'recent_students': recent_students,
    }
    return render(request, 'dashboard.html', context)