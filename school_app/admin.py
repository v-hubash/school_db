from django.contrib import admin
from .models import Subject, Teacher, ClassGroup, Student

admin.site.register(Subject)
admin.site.register(Teacher)
admin.site.register(ClassGroup)
admin.site.register(Student)