from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Fee
from .forms import FeeForm

@login_required
def fee_list(request):
    query = request.GET.get('q', '')
    fees = Fee.objects.filter(student__first_name__icontains=query) if query else Fee.objects.all()
    return render(request, 'fees/fee_list.html', {'fees': fees, 'query': query})

@login_required
def fee_create(request):
    form = FeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Fee record added.')
        return redirect('fee_list')
    return render(request, 'fees/fee_form.html', {'form': form})

@login_required
def fee_update(request, pk):
    fee = get_object_or_404(Fee, pk=pk)
    form = FeeForm(request.POST or None, instance=fee)
    if form.is_valid():
        form.save()
        messages.success(request, 'Fee updated.')
        return redirect('fee_list')
    return render(request, 'fees/fee_form.html', {'form': form})

@login_required
def fee_delete(request, pk):
    fee = get_object_or_404(Fee, pk=pk)
    if request.method == 'POST':
        fee.delete()
        messages.success(request, 'Fee deleted.')
        return redirect('fee_list')
    return render(request, 'fees/fee_confirm_delete.html', {'fee': fee})

def fee_list(request):
    return render(request, 'fees/fee_list.html')