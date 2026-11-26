from dataclasses import dataclass
from datetime import date, timedelta

@dataclass
class LoanRecord:
    book_title: str
    reader_name: str
    issue_date: date
    loan_period: int = 14

    def due_date(self) -> date:
        return self.issue_date + timedelta(days=self.loan_period)

    def calculate_fine(self, current_date: date, rate: int = 100) -> int:
        overdue = (current_date - self.due_date()).days
        return max(0, overdue * rate)