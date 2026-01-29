from declarations.models.declaration import Declaration
from payroll.models import PayrollPeriod

class DSNGenerator:
    @staticmethod
    def generate_dsn(period: PayrollPeriod):
        """
        Generates a dummy DSN for the period.
        """
        # In a real app, this would aggregate all PayrollRuns for the period
        # and format it according to the NEODeS standard (XML).

        content = f"<DSN><Period>{period.name}</Period><Data>...</Data></DSN>"

        declaration = Declaration.objects.create(
            period=period,
            declaration_type='DSN',
            content=content
        )
        return declaration
