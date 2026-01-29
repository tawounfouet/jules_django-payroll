from accounting.models.accounting_entry import AccountingEntry
from payroll.models import PayrollRun

class AccountingExportService:
    @staticmethod
    def generate_entries(payroll_run: PayrollRun):
        """
        Generates accounting entries for a finalized payroll run.
        This is a simplified example.
        """
        entries = []
        date = payroll_run.period.end_date

        # 641 - Rémunération du personnel (Debit Gross Salary)
        entries.append(AccountingEntry(
            payroll_run=payroll_run,
            date=date,
            account_number='641000',
            label=f"Salaire brut - {payroll_run.employee}",
            debit=payroll_run.gross_salary,
            credit=0
        ))

        # 645 - Charges patronales (Debit Employer Cost)
        employer_cost = payroll_run.total_employer_cost - payroll_run.gross_salary
        entries.append(AccountingEntry(
            payroll_run=payroll_run,
            date=date,
            account_number='645000',
            label=f"Charges patronales - {payroll_run.employee}",
            debit=employer_cost,
            credit=0
        ))

        # 421 - Personnel - Rémunérations dues (Credit Net Salary)
        entries.append(AccountingEntry(
            payroll_run=payroll_run,
            date=date,
            account_number='421000',
            label=f"Net à payer - {payroll_run.employee}",
            debit=0,
            credit=payroll_run.net_salary
        ))

        # 431 - Sécurité Sociale (Credit Employee + Employer Contributions)
        total_contributions = (payroll_run.gross_salary - payroll_run.net_salary) + \
                              (payroll_run.total_employer_cost - payroll_run.gross_salary)

        entries.append(AccountingEntry(
            payroll_run=payroll_run,
            date=date,
            account_number='431000',
            label=f"Cotisations URSSAF - {payroll_run.employee}",
            debit=0,
            credit=total_contributions
        ))

        # Bulk create
        AccountingEntry.objects.bulk_create(entries)
        return entries
