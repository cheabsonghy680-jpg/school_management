from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import SchoolClass
from .forms import ClassForm

@login_required
def class_list(request):
    query = request.GET.get('q', '')
    classes = SchoolClass.objects.filter(name__icontains=query) if query else SchoolClass.objects.all()
    return render(request, 'classes/class_list.html', {'classes': classes, 'query': query})

@login_required
def class_create(request):
    form = ClassForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Class added successfully.')
        return redirect('class_list')
    return render(request, 'classes/class_form.html', {'form': form})

@login_required
def class_update(request, pk):
    class_obj = get_object_or_404(SchoolClass, pk=pk) # Used class_obj because 'class' is a reserved word in Python
    form = ClassForm(request.POST or None, instance=class_obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Class updated.')
        return redirect('class_list')
    return render(request, 'classes/class_form.html', {'form': form})

@login_required
def class_delete(request, pk):
    class_obj = get_object_or_404(SchoolClass, pk=pk)
    if request.method == 'POST':
        class_obj.delete()
        messages.success(request, 'Class deleted.')
        return redirect('class_list')
    return render(request, 'classes/class_confirm_delete.html', {'class_obj': class_obj})