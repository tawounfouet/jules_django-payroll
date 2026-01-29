from payroll.models import PayrollRun, PayrollPeriod
from core.models import Employee

class PayrollQueries:
    @staticmethod
    def get_runs_for_period(period_id):
        """
        Returns all payroll runs for a given period.
        """
        return PayrollRun.objects.filter(period_id=period_id)

    @staticmethod
    def get_employee_run_history(employee_id):
        """
        Returns all payroll runs for a given employee, ordered by date desc.
        """
        return PayrollRun.objects.filter(employee_id=employee_id).order_by('-period__start_date')

    @staticmethod
    def get_total_cost_for_period(period_id):
        """
        Returns the total employer cost for a period.
        """
        runs = PayrollRun.objects.filter(period_id=period_id)
        return sum(run.total_employer_cost for run in runs)
