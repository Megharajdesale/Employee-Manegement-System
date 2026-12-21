from django.shortcuts import render,redirect
from .models import UserINfo

# Create your views here.

def GetEmpInfo(request):
    return render(request, "emp.html")

def EmpInfo(request):
    if request.method == "POST":
        emp_id = request.POST['emp_id']
        emp_name = request.POST['emp_name']
        emp_email = request.POST['emp_email']
        emp_salary = request.POST['emp_salary']
        city = request.POST['city']

        UserINfo.objects.create(
            emp_id = emp_id,
            emp_name = emp_name,
            emp_email = emp_email,
            emp_salary = emp_salary,
            city = city,

        )

        return render(request, "emp.html",{"msg" :"Employee Details submited !!!"})

def GetShowAllEmp(request):
    empdb = UserINfo.objects.all()
    return render(request,'showallemp.html', {"empdb":empdb})

def SearchPage(request):
    emp_id = request.POST.get('emp_id')
    if emp_id:
        empdb = UserINfo.objects.filter(emp_id = emp_id)
    else:
        empdb = UserINfo.objects.all()
    return render(request,'showallemp.html',{'empdb':empdb})

def GatUpdate(request):
    return render(request,'updatepage.html')

def ShowforuserUpdate(request):
    empdb = UserINfo.objects.all()
    emp_id = request.POST['emp_id']
    if emp_id:
        empdb = UserINfo.objects.get(emp_id__icontains =emp_id)
    return render(request,'updatepage.html',{"empdb":empdb})

def UpdatePage(request):
    if request.method == 'POST':
        emp_id = request.POST['emp_id']
        empdb = UserINfo.objects.get(emp_id = emp_id)
        empdb. emp_name = request.POST['emp_name']
        empdb.emp_email = request.POST['emp_email']
        empdb.emp_salary = request.POST['emp_salary']
        empdb.city = request.POST['city']

        empdb.save()
        return redirect('GetShowAllEmp')

def deletepage(request , emp_id):
    UserINfo.objects.filter(emp_id = emp_id).delete()

    empdb = UserINfo.objects.all()
    return render(request,'showallemp.html',{"empdb":empdb})












        


