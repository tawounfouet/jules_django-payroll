from django.db import models
from shared.enums import PayrollStatus

class PayrollPeriod(models.Model):
    name = models.CharField(max_length=50, help_text="e.g. 2024-01")
    start_date = models.DateField()
    end_date = models.DateField()
    is_closed = models.BooleanField(default=False)

    def __str__(self):
        return self.name
