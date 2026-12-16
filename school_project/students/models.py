from django.db import models

class Student(models.Model):
    roll_no = models.CharField(db_index=True, max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)

    def __name__(self):
        return f"{self.first_name} {self.last_name}"
