from django.db import models
from shared.enums import DeclarationStatus

class Declaration(models.Model):
    period = models.ForeignKey('payroll.PayrollPeriod', on_delete=models.CASCADE)
    declaration_type = models.CharField(max_length=50) # e.g., DSN, DPAE

    status = models.CharField(max_length=20, choices=DeclarationStatus.choices, default=DeclarationStatus.PENDING)
    content = models.TextField(help_text="Generated content (e.g. XML/JSON)")

    generated_at = models.DateTimeField(auto_now_add=True)
    submitted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.declaration_type} - {self.period} - {self.status}"
