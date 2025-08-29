from operation import Operation

def test_operation() -> None:
	operation = Operation(11_222_00, 'ATM deposit')
	assert operation.__str__() == "[+] R$ 11.222,00 (ATM deposit)"
	assert operation.cents == 1122200
	assert operation.operation_type == "credit"
	assert operation.description == "ATM deposit"

	operation = Operation(-1_352_203, 'Bank deposit')
	assert operation.__str__() == "[-] R$ 13.522,03 (Bank deposit)"
	assert operation.cents == -1352203
	assert operation.operation_type == "debit"
	assert operation.description == "Bank deposit"