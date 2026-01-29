from django.db import models

class AccountingEntry(models.Model):
    payroll_run = models.ForeignKey('payroll.PayrollRun', on_delete=models.CASCADE, related_name='accounting_entries')

    date = models.DateField()
    account_number = models.CharField(max_length=20) # Plan Comptable Général (e.g., 641, 421)
    label = models.CharField(max_length=255)

    debit = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    credit = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.date} - {self.account_number} - D:{self.debit} | C:{self.credit}"
