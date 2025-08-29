from password_validator import is_valid_password
import pytest

@pytest.mark.parametrize("password, validation",[
	("G7x@rL92q!", True),
	("mP$8vT1#keR!", True),
	("D3r!nZ8b@Uo", True),
	("W#9kY2$rmqT", True),
	("zX!7gR2@mLp", True),
	("T1#mZv9&kQe", True),
	("K8$owL!3rPz", True),
	("cN#5Vx!7Wul", True),
	("Y4@rPd9$zLm", True),
	("uM&3Qv8#tKr", True),
	("password1", False),
	("PASSWORD!", False),
	("12345678", False),
	("abc DEF1!", False),
	("aB1!", False),
	("thisisaverylongpassword123!", False),
	("A1!@#%^&*()", False),
	("noSpecialChar1", False),
	("NoDigits!", False),
	("ValidPass 1!", False),
])

def test_is_valid_password(password: str, validation: bool) -> None:
	assert is_valid_password(password) == validation