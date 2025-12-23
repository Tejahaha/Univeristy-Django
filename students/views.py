from django.shortcuts import render, get_object_or_404,redirect
from .models import Student, Enrollment
from .forms import StudentForm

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



def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('students:list')
    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {
        'form': form
    })

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('students:detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {
        'form': form,
        'student': student
    })
