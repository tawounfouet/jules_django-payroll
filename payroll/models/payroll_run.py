from django.db import models
from shared.enums import PayrollStatus

class PayrollRun(models.Model):
    employee = models.ForeignKey('core.Employee', on_delete=models.CASCADE)
    contract = models.ForeignKey('core.Contract', on_delete=models.CASCADE)
    period = models.ForeignKey('payroll.PayrollPeriod', on_delete=models.CASCADE)

    gross_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    net_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_employer_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    status = models.CharField(max_length=20, choices=PayrollStatus.choices, default=PayrollStatus.DRAFT)

    run_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('employee', 'period')

    def __str__(self):
        return f"Payroll {self.employee} - {self.period}"
