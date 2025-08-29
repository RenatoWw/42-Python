from utils import format_cents
from enum import Enum

class OperationType(Enum):
	DEBIT = "debit"
	CREDIT = "credit"

class Operation:
	"A class that simulates a financial transaction"

	cents: int
	operation_type: str
	description: str

	def __init__(self, cents: int, description: str) -> None:
		"The construction method"
		self.cents = cents
		self.description = description
		if self.cents == 0:
			raise ValueError("Value cannot be zero.")
		elif cents < 0:
			self.operation_type = OperationType.DEBIT.value
		else:
			self.operation_type = OperationType.CREDIT.value

	def __str__(self) -> str:
		"The string representation of the class"
		return f"{format_cents(self.cents)} ({self.description})"

	def __repr__(self) -> str:
		"The string representation of the class"
		return f"Operation:(cents={self.cents}, operation_type='{self.operation_type}', description='{self.description}'"
