from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .models import Employee
from .forms import EmployeeForm, EmployeeUserForm
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

# Display Employees

@login_required
def employee_list(request):

    if not request.user.is_staff:
        return HttpResponseForbidden("Access Denied")
    
    search = request.GET.get('search')

    if search:
        employees = Employee.objects.filter(
            Q(name__icontains=search) |
            Q(employee_id__icontains=search) |
            Q(department__icontains=search)
        )
    else:
        employees = Employee.objects.all()

    context = {
        'employees': employees
    }

    return render(request, 'employees/employee_list.html', context)


# Add
@login_required
def employee_add(request):

    if not request.user.is_staff:
        return HttpResponseForbidden("Access Denied")

    if request.method == 'POST':

        employee_form = EmployeeForm(request.POST)
        user_form = EmployeeUserForm(request.POST)

        if employee_form.is_valid() and user_form.is_valid():
            username = user_form.cleaned_data['username']

            if User.objects.filter(username=username).exists():
                return render(request, 'employees/employee_form.html', {
                    'employee_form': employee_form,
                    'user_form': user_form,
                    'error': 'Username already exists.'
                })

            user = User.objects.create_user(
                username=username,
                password=user_form.cleaned_data['password'],
                email=employee_form.cleaned_data['email']
            )

            employee = employee_form.save(commit=False)
            employee.user = user
            employee.save()

            messages.success(request, "Employee added succcessfully!")

            return redirect('employee_list')

    else:
        employee_form = EmployeeForm()
        user_form = EmployeeUserForm()

    context = {
        'employee_form': employee_form,
        'user_form': user_form
    }

    return render(request, 'employees/employee_form.html', context)


# Update Employee
@login_required
def employee_update(request, id):

    if not request.user.is_staff:
        return HttpResponseForbidden("Access Denied")

    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            messages.success(request, "Employee updates successfully!")
            return redirect('employee_list')

    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employees/employee_update.html', {
        'form': form
    })


# Delete Employee
@login_required
def employee_delete(request, id):

    if not request.user.is_staff:
        return HttpResponseForbidden("Access Denied")

    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        # Delete linked Django User
        employee.user.delete()
        messages.success(request, "Employee deleted successfully!")
        return redirect('employee_list')

    return render(request, 'employees/employee_delete.html', {
        'employee': employee
    })