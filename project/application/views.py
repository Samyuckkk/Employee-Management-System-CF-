from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Employee

# Create your views here.

def index(request):

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('role_redirect')
        else:
            messages.error(request, 'Incorrect email or password!')

    return render(request, 'index.html')

def role_redirect(request):

    user = request.user

    if user.groups.filter(name='hr'):
        return redirect('hr_dash')
    elif user.groups.filter(name='admin'):
        return redirect('admin_dash')

    return render(request, 'index.html')

def hr_dash(request):

    employees = Employee.objects.all()
    return render(request, 'hr_dash.html', {'employees': employees})

def admin_dash(request):

    return render(request, 'admin_dash.html')

def employee_list(request):
    search_query = request.GET.get('search', '')
    dept_filter = request.GET.get('department', '')
    role_filter = request.GET.get('role', '')

    employees = Employee.objects.all()

    if search_query:
        employees = employees.filter(name__icontains=search_query)
    if dept_filter:
        employees = employees.filter(department__icontains=dept_filter)
    if role_filter:
        employees = employees.filter(role__icontains=role_filter)

    return render(request, 'hr_dash.html', {'employees': employees})


@login_required
def add_employee(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        role = request.POST.get('role')
        department = request.POST.get('department')
        salary = request.POST.get('salary')
        contact = request.POST.get('contact')
        status = request.POST.get('status', 'Active')

        Employee.objects.create(
            name=name,
            role=role,
            department=department,
            salary=salary,
            contact=contact,
            status=status
        )
        messages.success(request, 'Employee added successfully!')
        return redirect('employee_list')

    return render(request, 'hr_dash.html')

@login_required
def edit_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        employee.name = request.POST.get('name')
        employee.role = request.POST.get('role')
        employee.department = request.POST.get('department')
        employee.salary = request.POST.get('salary')
        employee.contact = request.POST.get('contact')
        employee.status = request.POST.get('status', 'Active')
        employee.save()

        messages.success(request, 'Employee updated successfully!')
        return redirect('employee_list')

    return render(request, 'hr_dash.html', {'employee': employee})


@login_required
def delete_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully!')
        return redirect('employee_list')
    return render(request, 'hr_dash.html', {'employee': employee})