from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from employees.models import Employee
from .models import Leave
from .forms import LeaveForm
from django.http import HttpResponseForbidden
from django.contrib import messages



@login_required
def apply_leave(request):

    if request.user.is_staff:
        return HttpResponseForbidden("Admins cannot apply for leave!")

    employee = Employee.objects.get(user=request.user)

    if request.method == 'POST':
        form = LeaveForm(request.POST)

        if form.is_valid():
            leave = form.save(commit=False)
            leave.employee = employee
            leave.status = 'Pending'
            leave.save()
            messages.success(request, "Leave applied successfully!")
            return redirect('my_leaves')

    else:

        form = LeaveForm()

    context = {
        'form': form
    }

    return render(request, 'leaves/apply_leave.html', context)



@login_required
def my_leaves(request):

    if request.user.is_staff:
        return HttpResponseForbidden("Admins do not have leave history")

    employee = Employee.objects.get(user=request.user)
    leaves = Leave.objects.filter(employee=employee).order_by('-applied_on')
    context = {
        'leaves': leaves
    }

    return render(request, 'leaves/my_leaves.html', context)


from django.contrib.auth.decorators import login_required

@login_required
def leave_list(request):

    if not request.user.is_staff:
        return HttpResponseForbidden("Access Denied")

    leaves = Leave.objects.all().order_by('-applied_on')
    status = request.GET.get('status')
    leave_type = request.GET.get('leave_type')

    if status:
        leaves = leaves.filter(status=status)

    if leave_type:
        leaves = leaves.filter(leave_type=leave_type)

    context = {
        'leaves': leaves,
        'selected_status': status,
        'selected_leave_type': leave_type,
    }
    return render(request, 'leaves/leave_list.html', context)


@login_required
def approve_leave(request, id):

    if not request.user.is_staff:
        return HttpResponseForbidden("Access Denied")

    leave = get_object_or_404(Leave, id=id)
    leave.status = 'Approved'
    leave.save()

    messages.success(request, "Leave approved successfully!")

    return redirect('leave_list')


@login_required
def reject_leave(request, id):

    leave = get_object_or_404(Leave, id=id)
    leave.status = 'Rejected'
    leave.save()

    messages.success(request, "Leave rejected successfully")

    return redirect('leave_list')