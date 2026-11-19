from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, Max_length_validator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.
class User(AbstractUser):
    pass

class Doctor(User):
    licence_number = models.CharField(max_length=6, unique=True , validators=[MinLengthValidator(6), Max_length_validator(6)])
    phone = models.CharField(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialities = models.ManyToManyField("AccountApp.Specialty", related_name="doctors")

number_validator = RegexValidator(regex=r'^\d{8}$', message='this number must contain 8 digits')
def validate_birth_date(v):
    if v > timezone.localdate():
        raise ValidationError("la date de naissance n'est pas valide")

class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, validators=[number_validator])
    phone = models.CharField(max_length=8, validators=[number_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Specialty(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    