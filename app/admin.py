from django.contrib import admin
from app.models import Employee
# Register your models here.
@admin.register(Employee)
class Admin_model(admin.ModelAdmin):
    list_display=[id,"Ename","Email","Age"]