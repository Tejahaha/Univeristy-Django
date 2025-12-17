from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Student, Faculty, Course, Enrollment

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'id_number', 'year', 'branch')
    search_fields = ('name', 'id_number', 'email')
    list_filter = ('year', 'branch')

class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 1

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'code', 'credits', 'faculty')
    search_fields = ('title', 'code')
    list_filter = ('faculty',)
    inlines = [EnrollmentInline]

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'email')
    search_fields = ('name', 'email')
