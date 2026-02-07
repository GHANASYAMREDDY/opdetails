from django.db import models
from django.utils import timezone
from datetime import timedelta


class Patient(models.Model):
    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    )

    op_number = models.CharField(
        max_length=10,
        unique=True,
        editable=False
    )
    name = models.CharField(max_length=100, db_index=True)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=15, db_index=True)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.op_number:
            last_patient = Patient.objects.order_by('-id').first()
            next_id = last_patient.id + 1 if last_patient else 1
            self.op_number = f"OP{next_id:05d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.op_number} - {self.name}"


class OPVisit(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='visits'
    )
    visit_date = models.DateField(default=timezone.localdate, db_index=True)
    valid_until = models.DateField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['visit_date']),
        ]

    def save(self, *args, **kwargs):
        if not self.valid_until:
            self.valid_until = self.visit_date + timedelta(days=3)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient.op_number} - {self.patient.name}"
