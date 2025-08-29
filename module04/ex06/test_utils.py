from utils import format_cents
import pytest

@pytest.mark.parametrize("integer, string_output",[
	(11_222_00, "[+] R$ 11.222,00"),
	(-2044, "[-] R$ 20,44"),
	(2044, "[+] R$ 20,44"),
	(1424242, "[+] R$ 14.242,42"),
	(-1424242, "[-] R$ 14.242,42")
])

def test_format_cents(integer: int, string_output: str) -> None:
    assert format_cents(integer) == string_output
