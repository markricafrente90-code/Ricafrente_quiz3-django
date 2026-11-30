from django.db import models

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    course = models.CharField(max_length=50, default="BSIT")
    year_section = models.CharField(max_length=20)
    status = models.CharField(max_length=20, default="Enrolled")

    date_of_birth = models.DateField()
    gender = models.CharField(max_length=15)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    address = models.TextField()

    previous_school = models.CharField(max_length=150)
    guardian_name = models.CharField(max_length=100)
    guardian_contact = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.student_id} - {self.last_name}, {self.first_name}"