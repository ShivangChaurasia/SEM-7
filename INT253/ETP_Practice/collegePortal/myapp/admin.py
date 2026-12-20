from django.contrib import admin

from .models import Student
# admin.site.register(Student)

class StudentAdmin(admin.ModelAdmin):
    list_display = ['id','name','email','age','phone']
    search_fields=['id','phone','email']
    list_filter=['age','name']

admin.site.register(Student,StudentAdmin)
