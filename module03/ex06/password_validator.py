import string

def is_valid_password(password: str) -> bool:
	"Verifies that a password is valid"
	if len_check(password) == False:
		return False
	elif lowercase_check(password) == False:
		return False
	elif uppercase_check(password) == False:
		return False
	elif digit_check(password) == False:
		return False
	elif space_check(password) != False:
		return False
	elif special_check(password) == False:
		return False
	return True

def len_check(password: str) -> bool:
	"Checks if the password has a len between 8 and 16 characters, returning true or false"
	if len(password) > 8 and len(password) < 16:
		return True
	return False

def lowercase_check(password: str) -> bool:
	"Checks if the password has a lowercase character, returning true or false"
	return any(char.islower() for char in password)

def uppercase_check(password: str) -> bool:
	"Checks if the password has a uppercase character, returning true or false"
	return any(char.isupper() for char in password)

def digit_check(password: str) -> bool:
	"Checks if the password has a digit, returning true or false"
	return any(char.isdigit() for char in password)

def space_check(password: str) -> bool:
	"Checks if the password has a space, returning true or false"
	return any(char.isspace() for char in password)

def special_check(password: str) -> bool:
	"Checks if the password has any special character, returning true or false"
	return bool(set(password).intersection(set(string.punctuation)))