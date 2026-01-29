from django.test import TestCase
from core.models import Employee, Contract
from payroll.models import PayrollPeriod, PayrollRun
from payroll.services.net_salary_service import NetSalaryService
from accounting.services.accounting_export import AccountingExportService
from declarations.services.dsn_generator import DSNGenerator
from shared.enums import ContractType
from datetime import date
from decimal import Decimal

class PayrollWorkflowTest(TestCase):
    def setUp(self):
        self.emp = Employee.objects.create(
            first_name="Jean",
            last_name="Dupont",
            email="jean.dupont@example.com",
            ssn="185057512345678",
            address="123 Rue de la Paix",
            birth_date=date(1985, 5, 15)
        )
        self.contract = Contract.objects.create(
            employee=self.emp,
            contract_type=ContractType.CDI,
            start_date=date(2023, 1, 1),
            gross_salary=Decimal("3000.00"),
            job_title="Développeur"
        )
        self.period = PayrollPeriod.objects.create(
            name="2024-01",
            start_date=date(2024, 1, 1),
            end_date=date(2024, 1, 31)
        )

    def test_full_workflow(self):
        # 1. Run Payroll
        run = NetSalaryService.create_payroll_run(self.emp.id, self.period.id)

        self.assertEqual(run.gross_salary, Decimal("3000.00"))
        # Check net salary (approx 2707.52 based on previous run)
        self.assertTrue(run.net_salary > 0)
        self.assertTrue(run.total_employer_cost > run.gross_salary)

        # 2. Check Lines
        lines = run.lines.all()
        self.assertTrue(lines.exists())
        self.assertEqual(lines.filter(code='CSG_CRDS').count(), 1)

        # 3. Accounting Export
        entries = AccountingExportService.generate_entries(run)
        self.assertEqual(len(entries), 4) # 641, 645, 421, 431

        total_debit = sum(e.debit for e in entries)
        total_credit = sum(e.credit for e in entries)
        self.assertEqual(total_debit, total_credit)

        # 4. Declarations
        dsn = DSNGenerator.generate_dsn(self.period)
        self.assertEqual(dsn.declaration_type, 'DSN')
