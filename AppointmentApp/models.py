
from django.db import models
from AccountApp.models import Doctor, Patient
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils import timezone


class Appointment(models.Model):

    reason = models.TextField()

    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )

    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELLED = "CANCELLED", "Annulé"

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    duration_minutes = models.PositiveIntegerField(default=30)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    appointment_date = models.DateTimeField()

    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    def clean(self):
        super().clean()

        date_is_new_or_changed = self._state.adding

        if self.pk:
            old_date = Appointment.objects.filter(
                pk=self.pk
            ).values_list('appointment_date', flat=True).first()

            date_is_new_or_changed = (
                old_date != self.appointment_date
            )

        if (
            date_is_new_or_changed
            and self.appointment_date
            and self.appointment_date <= timezone.now()
        ):
            raise ValidationError({
                'appointment_date':
                "La date du rendez-vous doit être postérieure à maintenant."
            })

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date'
            )
        ]

        ordering = ['appointment_date']

    def __str__(self):
        return (
            f"Rendez-vous de {self.patient} "
            f"avec {self.doctor} "
            f"le {self.appointment_date}"
        )
