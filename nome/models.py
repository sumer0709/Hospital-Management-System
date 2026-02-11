from django.db import models

# staffmgmt/models.py
from django.db import models

class ShiftRecord(models.Model):
    hospital = models.CharField(max_length=200)
    department = models.CharField(max_length=100)
    shift_date = models.DateField()
    shift_slot = models.CharField(max_length=20)  # e.g., "morning", "evening", "night"
    scheduled_staff = models.IntegerField()       # number of staff planned for shift
    present_staff = models.IntegerField()         # number actually present
    patient_count = models.IntegerField(default=0)
    avg_patient_acuity = models.FloatField(default=0.0)  # 0..1 scale maybe
    emergencies_count = models.IntegerField(default=0)
    leaves_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)




# Create your models here.
