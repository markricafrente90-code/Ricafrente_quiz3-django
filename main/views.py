from django.shortcuts import get_object_or_404, render
from .models import Student

def student_profiles(request, student_id=None):
    students = Student.objects.order_by("last_name", "first_name")
    selected_student = None

    if student_id is not None:
        selected_student = get_object_or_404(Student, pk=student_id)
    elif students.exists():
        selected_student = students.first()

    return render(request, "main/student_profiles.html", {
        "students": students,
        "selected_student": selected_student,
    })