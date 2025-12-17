from django.shortcuts import render, get_object_or_404
from .models import Student, Enrollment


def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {
        'students': students
    })


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)

    enrollments = Enrollment.objects.filter(
        student=student
    ).select_related('course')

    return render(request, 'students/student_detail.html', {
        'student': student,
        'enrollments': enrollments
    })
