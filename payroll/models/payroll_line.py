from django.db import models

class PayrollLine(models.Model):
    payroll_run = models.ForeignKey('payroll.PayrollRun', related_name='lines', on_delete=models.CASCADE)

    code = models.CharField(max_length=50)
    label = models.CharField(max_length=255)

    base = models.DecimalField(max_digits=12, decimal_places=2)
    rate_employee = models.DecimalField(max_digits=5, decimal_places=4)
    amount_employee = models.DecimalField(max_digits=10, decimal_places=2)

    rate_employer = models.DecimalField(max_digits=5, decimal_places=4)
    amount_employer = models.DecimalField(max_digits=10, decimal_places=2)

    category = models.CharField(max_length=50) # health, retirement, tax, etc.

    def __str__(self):
        return f"{self.code} - {self.amount_employee}/{self.amount_employer}"
