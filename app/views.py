from django.shortcuts import render
from app.models import Employee
from django.http import HttpResponse
# Create your views here.
def add_to_data(request):
    Employee.objects.create(Ename="Ram",Email="ram23@gmail.co",Age=20)
    return HttpResponse("succesfully add_to_data")

def add_to_data1(request):
    emp=Employee.objects.create(Ename="kishna",Email="Kishna@gmail.com",Age=30)
    emp.save()
    return HttpResponse("data have saved ")
def del_to_del(request):

    Employee.objects.filter(Ename="kishna").delete()
    

    return HttpResponse('succesfuly delete')

