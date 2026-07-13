from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from employees.models import Employee
from leaves.models import Leave


@login_required
def dashboard(request):

    if request.user.is_staff:

        context = {
            'is_admin': True,
            'total_employees': Employee.objects.count(),
            'pending_leaves': Leave.objects.filter(status='Pending').count(),
            'approved_leaves': Leave.objects.filter(status='Approved').count(),
            'rejected_leaves': Leave.objects.filter(status='Rejected').count(),
        }

    else:

        employee = Employee.objects.get(user=request.user)
        context = {
            'is_admin': False,
            'total_leaves': Leave.objects.filter(employee=employee).count(),
            'pending': Leave.objects.filter(
                employee=employee,
                status='Pending'
            ).count(),
            'approved': Leave.objects.filter(
                employee=employee,
                status='Approved'
            ).count(),
            'rejected': Leave.objects.filter(
                employee=employee,
                status='Rejected'
            ).count(),
        }

    return render(request, 'dashboard/dashboard.html', context)