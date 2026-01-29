from shared.constants import PMSS_2024
from decimal import Decimal, InvalidOperation
import re

class RuleEngine:
    def __init__(self, context):
        """
        context: dict containing variables like gross_salary, etc.
        """
        self.context = context.copy()
        # Inject constants
        self.context['PMSS'] = PMSS_2024
        self.context['min'] = min
        self.context['max'] = max
        self.context['Decimal'] = Decimal

    def _prepare_formula(self, formula):
        """
        Wraps float literals in Decimal() to ensure precision.
        e.g. "gross_salary * 0.9825" -> "gross_salary * Decimal('0.9825')"
        """
        # Regex to find numbers that look like floats (e.g., 0.9825, 12.34)
        # Avoid integers to keep it simple, though Decimal(int) is fine.
        return re.sub(r'(\d+\.\d+)', r"Decimal('\1')", formula)

    def calculate_base(self, formula):
        """
        Evaluates a string formula using the context.
        """
        try:
            # Prepare formula for Decimal arithmetic
            safe_formula = self._prepare_formula(formula)

            # WARNING: eval is used here. In production, use a safe expression parser library.
            result = eval(safe_formula, {"__builtins__": None}, self.context)
            return Decimal(result)
        except Exception as e:
            print(f"Error calculating formula '{formula}': {e}")
            return Decimal('0.00')

    def compute_rule(self, rule_def, gross_salary):
        """
        Computes a single rule.
        rule_def: dict from JSON
        """
        # Update context just in case
        self.context['gross_salary'] = Decimal(str(gross_salary))

        base = self.calculate_base(rule_def['base'])

        rate_employee = Decimal(str(rule_def['rate_employee']))
        amount_employee = base * rate_employee

        rate_employer = Decimal(str(rule_def['rate_employer']))
        amount_employer = base * rate_employer

        return {
            'code': rule_def['code'],
            'label': rule_def['label'],
            'base': base,
            'rate_employee': rate_employee,
            'amount_employee': amount_employee,
            'rate_employer': rate_employer,
            'amount_employer': amount_employer,
            'category': rule_def['category']
        }
