from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Teacher
from .forms import TeacherForm

@login_required
def teacher_list(request):
    query = request.GET.get('q', '')
    teachers = Teacher.objects.filter(first_name__icontains=query) if query else Teacher.objects.all()
    return render(request, 'teachers/teacher_list.html', {'teachers': teachers, 'query': query})

@login_required
def teacher_create(request):
    form = TeacherForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Teacher added successfully.')
        return redirect('teacher_list')
    return render(request, 'teachers/teacher_form.html', {'form': form})

@login_required
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, request.FILES or None, instance=teacher)
    if form.is_valid():
        form.save()
        messages.success(request, 'Teacher updated.')
        return redirect('teacher_list')
    return render(request, 'teachers/teacher_form.html', {'form': form})

@login_required
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        messages.success(request, 'Teacher deleted.')
        return redirect('teacher_list')
    return render(request, 'teachers/teacher_confirm_delete.html', {'teacher': teacher})

def teacher_list(request):
    return render(request, 'teachers/teacher_list.html')