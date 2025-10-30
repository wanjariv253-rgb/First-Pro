from django.db import models
from django.contrib.auth.models import User  # to link created_by and updated_by to logged-in users
from .constants import GENDER_CHOICES, DEPARTMENT_CHOICES, COURSE_CHOICES

class Student(models.Model):
    roll_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    mobile_no = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    department = models.CharField(max_length=10, choices=DEPARTMENT_CHOICES)
    course = models.CharField(max_length=10, choices=COURSE_CHOICES)
    city = models.CharField(max_length=50)
    
    # 🔹 Audit Fields
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        User,
        related_name='students_created',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    updated_at = models.DateTimeField(auto_now=True)
    updated_by = models.ForeignKey(
        User,
        related_name='students_updated',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    class Meta:
        db_table = 'Student_Registration'

    def __str__(self):
        return f"{self.roll_no} - {self.name}"


# from django.db import models
# from .constants import GENDER_CHOICES, DEPARTMENT_CHOICES, COURSE_CHOICES

# class Student(models.Model):

#     roll_no = models.CharField(max_length=20, unique=True)
#     name = models.CharField(max_length=100)
#     date_of_birth = models.DateField()
#     mobile_no = models.CharField(max_length=15)
#     email = models.EmailField(unique=True)
#     password = models.CharField(max_length=128)
#     gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
#     department = models.CharField(max_length=10, choices=DEPARTMENT_CHOICES)
#     course = models.CharField(max_length=10, choices=COURSE_CHOICES)
#     city = models.CharField(max_length=50)

#     class Meta:
#         db_table = 'Student_Registration'
        
#     def __str__(self):
#         return f"{self.roll_no} - {self.name}"
