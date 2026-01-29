from payroll.models import PayrollRun, PayrollPeriod
from core.models import Employee, Contract
from shared.enums import PayrollStatus
from .payroll_calculator import PayrollCalculator
from django.db import transaction

class NetSalaryService:
    @staticmethod
    def create_payroll_run(employee_id, period_id):
        with transaction.atomic():
            employee = Employee.objects.get(pk=employee_id)
            period = PayrollPeriod.objects.get(pk=period_id)

            # Find active contract
            contract = employee.contracts.filter(is_active=True).first()
            if not contract:
                raise ValueError(f"No active contract for employee {employee}")

            # Create or get draft run
            run, created = PayrollRun.objects.get_or_create(
                employee=employee,
                period=period,
                defaults={'contract': contract, 'status': PayrollStatus.DRAFT}
            )

            # Calculate
            calculator = PayrollCalculator()
            calculator.calculate_run(run)

            return run
