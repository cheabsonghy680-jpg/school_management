from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Attendance
from .forms import AttendanceForm

@login_required
def attendance_list(request):
    query = request.GET.get('q', '')
    # Searches by the student's first name. Adjust if your model links differently.
    attendances = Attendance.objects.filter(student__first_name__icontains=query) if query else Attendance.objects.all()
    return render(request, 'attendance/attendance_list.html', {'attendances': attendances, 'query': query})

@login_required
def attendance_create(request):
    form = AttendanceForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Attendance recorded.')
        return redirect('attendance_list')
    return render(request, 'attendance/attendance_form.html', {'form': form})

@login_required
def attendance_update(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    form = AttendanceForm(request.POST or None, instance=attendance)
    if form.is_valid():
        form.save()
        messages.success(request, 'Attendance updated.')
        return redirect('attendance_list')
    return render(request, 'attendance/attendance_form.html', {'form': form})

@login_required
def attendance_delete(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        attendance.delete()
        messages.success(request, 'Attendance record deleted.')
        return redirect('attendance_list')
    return render(request, 'attendance/attendance_confirm_delete.html', {'attendance': attendance})