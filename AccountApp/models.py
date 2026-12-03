
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import (
    MinLengthValidator,
    MaxLengthValidator,
    RegexValidator
)
from django.utils import timezone
from django.core.exceptions import ValidationError


class User(AbstractUser):

    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"


phone_validator = RegexValidator(
    regex=r'^\d{8}$',
    message="Le numéro de téléphone doit contenir exactement 8 chiffres."
)


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError(
            "La date de naissance doit être antérieure à aujourd'hui."
        )
validate_birth_date = validate_past_date


class Specialty(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        verbose_name = "Spécialité"
        verbose_name_plural = "Spécialités"

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[
            MinLengthValidator(6),
            MaxLengthValidator(6)
        ]
    )
    class Meta:
        verbose_name = "Médecin"
        verbose_name_plural = "Médecins"

    phone = models.CharField(
        max_length=8,
        validators=[phone_validator]
    )

    specialties = models.ManyToManyField(
        Specialty,
        related_name="doctors"
    )

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le CIN doit contenir exactement 8 chiffres."
            )
        ]
    )

    phone = models.CharField(
        max_length=8,
        validators=[phone_validator]
    )

    birth_date = models.DateField(
        validators=[validate_past_date]
    )
    
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
