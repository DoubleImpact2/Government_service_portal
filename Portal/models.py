from django.db import models

# Create your models here.

class GovernmentServiceApplication(models.Model):
    SERVICE_CHOICES = [
        ('passport', 'Passport'),
        ('license', 'Driver’s License'),
        ('id_card', 'National ID Card'),
        ('birth_cert', 'Birth Certificate'),
        ('marriage_cert', 'Marriage Certificate'),
        ('SMEDAN', 'SME validation'),
        ('ACGSF', 'Business registration'),
        ('other', 'Other'),
    ]

    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    service_type = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    application_date = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.full_name} - {self.service_type}"
