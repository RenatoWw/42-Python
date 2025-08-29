from account import Account

class Bank(Account):
	"A bank class that allow transfer between accounts"
	__accounts: list[Account] = []

	def __init__(self, account_id: str, cpf: int) -> None:
		super().__init__(account_id, cpf)

	def add_account(account: Account) -> None:
		"Add an account to the bank"
		# self.__accounts = account

	def get_account_by_cpf(cpf: str) -> str:
		"Returns the account with the matching cpf"
		for accid, acccpf in self.__accounts.key():
			if acccpf == cpf:
				return f"Account({self.__accounts.key()})"

	def get_account_by_id(account_id: int) -> None:
		"Returns the account with the matching id"

	def transfer(source_account: int, destination_account: int, value: int, description: str):
		"A transfer method"

acc = Account(123, '123.456.789-10')
acc2 = Account(321, '321.456.789-10')
bank = Bank(acc.account_id, acc.cpf)
bank.add_account(acc2)
print(acc2)