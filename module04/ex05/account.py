from utils import format_cents
from typing import Any

class InsufficientBalance(Exception):
	"A new exception that returns a error if the owner of the account doesn't have sufficient balance to withdraw"
	def __init__(self, message: str="") -> None:
		super().__init__("Insufficient Balance" if not message else message)

class Account:
	"A class that creates a new bank account with deposit and withdraw methods"
	account_id: int
	cpf: str
	__balance: int
	__operations: list[Any]

	def __init__(self, account_id: int, cpf: str) -> None:
		"The construction method"
		self.account_id = account_id
		self.cpf = cpf
		self.__balance = 0
		self.__operations = []

	def __str__(self) -> str:
		"The string representation of the class"
		return f"Account: {self.account_id}\nBalance: {format_cents(self.__balance)}"

	def __repr__(self) -> str:
		"The string representation of the class"
		return f"Account({self.account_id}, '{self.cpf}')"

	def get_balance(self) -> int:
		"Returns the balance of the user"
		return self.__balance

	def deposit(self, amount: int, description: str) -> None:
		"Method to deposit money into the user's account"
		if amount < 0:
			raise ValueError("valor deve ser > 0")
		self.__balance += amount
		self.__operations.append(format_cents(amount))
		self.__operations.append(description)

	def withdraw(self, amount: int, description: str) -> None:
		"Method to withdraw money into the user's account"
		if amount > self.__balance:
			raise InsufficientBalance()
		if amount < 0:
			raise ValueError("valor deve ser > 0")
		self.__balance -= amount
		self.__operations.append(format_cents(-amount))
		self.__operations.append(description)

	def statement(self) -> None:
		"Method to return the list of operations the user has made"
		for i in range(0, len(self.__operations) - 1, 2):
			print(f"{self.__operations[i]} ({self.__operations[i + 1]})")
		print(f"Balance: {format_cents(self.__balance)}")

# account = Account(123, '123.456.789-10')
# account.deposit(1122200, 'Empréstimo agiota')
# account.deposit(1050000, 'Venda palio')
# account.withdraw(1900000, 'Tigrinho')
# account.deposit(1700000, 'Empréstimo banco')
# account.withdraw(19050000, 'Pagamento agiota')
# # print(account)
# account.statement()