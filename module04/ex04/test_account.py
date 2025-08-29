from account import Account

def test_account_creation() -> None:
	account = Account(123, '123-456-789-10')
	assert account.account_id == 123
	assert account.cpf == '123-456-789-10'

def test_operations() -> None:
	account = Account(123, '123-456-789-10')
	assert account.get_balance() == 0
	account.deposit(1050000, 'Tiger platform')
	assert account.get_balance() == 1050000
	account.withdraw(500000, 'Tiger platform')
	assert account.get_balance() == 550000
	