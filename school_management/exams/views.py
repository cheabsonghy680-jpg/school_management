from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Exam
from .forms import ExamForm

@login_required
def exam_list(request):
    query = request.GET.get('q', '')
    exams = Exam.objects.filter(name__icontains=query) if query else Exam.objects.all()
    return render(request, 'exams/exam_list.html', {'exams': exams, 'query': query})

@login_required
def exam_create(request):
    form = ExamForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Exam added successfully.')
        return redirect('exam_list')
    return render(request, 'exams/exam_form.html', {'form': form})

@login_required
def exam_update(request, pk):
    exam = get_object_or_404(Exam, pk=pk)
    form = ExamForm(request.POST or None, instance=exam)
    if form.is_valid():
        form.save()
        messages.success(request, 'Exam updated.')
        return redirect('exam_list')
    return render(request, 'exams/exam_form.html', {'form': form})

@login_required
def exam_delete(request, pk):
    exam = get_object_or_404(Exam, pk=pk)
    if request.method == 'POST':
        exam.delete()
        messages.success(request, 'Exam deleted.')
        return redirect('exam_list')
    return render(request, 'exams/exam_confirm_delete.html', {'exam': exam})

def exam_list(request):
    return render(request, 'exams/exam_list.html')