from django.db import models

class Client(models.Model):
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, unique=True)
    password = models.CharField(max_length=128)
    birth_date = models.DateField()
    gender = models.CharField(max_length=10, choices=[('М', 'М'), ('Ж', 'Ж')])
    discount = models.FloatField(default=0)
    is_admin = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.last_name} {self.first_name}'
