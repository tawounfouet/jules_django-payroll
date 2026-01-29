from django.db import models
from shared.enums import ContractType

class Contract(models.Model):
    employee = models.ForeignKey('core.Employee', on_delete=models.CASCADE, related_name='contracts')
    contract_type = models.CharField(max_length=20, choices=ContractType.choices)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    gross_salary = models.DecimalField(max_digits=10, decimal_places=2, help_text="Salaire brut mensuel")
    job_title = models.CharField(max_length=100)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.contract_type} - {self.employee}"
