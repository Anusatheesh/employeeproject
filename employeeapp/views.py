from django.shortcuts import render,redirect
from .models import Employee

# Create your views here.

def employee(request):
    employ = Employee.objects.all()

    if request.method=='POST':
        name=request.POST.get('name')
        department=request.POST.get('department')
        salary=request.POST.get('salary')

        emp=Employee(name=name,department=department,salary=salary)
        emp.save()
        return redirect('/')
    return render(request,'emp.html',{'employ':employ})

def details_view(request,emp_id):
    emp=Employee.objects.get(id=emp_id)
    return render(request,'details_view.html',{'emp':emp})

def delete_emp(request,emp_id):
    emp=Employee.objects.get(id=emp_id)
    if request.method=='POST':
        emp.delete()
        return redirect('/')

    return render(request,'delete_emp.html',{'emp':emp})

def update_emp(request,emp_id):
    emp=Employee.objects.get(id=emp_id)
    if request.method=='POST':
        name=request.POST.get('name')
        department=request.POST.get('department')
        salary=request.POST.get('salary')
        emp.name=name
        emp.department=department
        emp.salary=salary
        emp.save()
        return redirect('/')
    return render(request, 'update_emp.html', {'emp':emp})