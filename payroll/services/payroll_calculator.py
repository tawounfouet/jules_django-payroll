from regulations.loaders.rule_loader import RuleLoader
from .rule_engine import RuleEngine
from payroll.models import PayrollLine, PayrollRun
from decimal import Decimal

class PayrollCalculator:
    def __init__(self):
        self.rule_loader = RuleLoader()
        self.rules = self.rule_loader.load_rules()

    def calculate_run(self, payroll_run: PayrollRun):
        """
        Performs the calculation for a PayrollRun instance.
        Populates PayrollLines and updates PayrollRun totals.
        """
        gross_salary = payroll_run.contract.gross_salary # This is already Decimal

        # Context for the engine
        context = {
            'gross_salary': gross_salary,
            # Add other variables if needed (e.g. days worked)
        }

        engine = RuleEngine(context)

        total_employee_deduction = Decimal('0.00')
        total_employer_cost = Decimal('0.00')

        # Clear existing lines if re-calculating
        payroll_run.lines.all().delete()

        for rule in self.rules:
            result = engine.compute_rule(rule, gross_salary)

            PayrollLine.objects.create(
                payroll_run=payroll_run,
                code=result['code'],
                label=result['label'],
                base=result['base'],
                rate_employee=result['rate_employee'],
                amount_employee=result['amount_employee'],
                rate_employer=result['rate_employer'],
                amount_employer=result['amount_employer'],
                category=result['category']
            )

            total_employee_deduction += result['amount_employee']
            total_employer_cost += result['amount_employer']

        payroll_run.gross_salary = gross_salary
        payroll_run.net_salary = gross_salary - total_employee_deduction
        payroll_run.total_employer_cost = gross_salary + total_employer_cost
        payroll_run.save()

        return payroll_run
