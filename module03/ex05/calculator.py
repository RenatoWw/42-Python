from typing import Any

def add(num1: int, num2: int) -> int:
	"Returns the sum of two numbers"
	return num1 + num2

def subtract(num1: int, num2: int) -> int:
	"Returns the subtract of two numbers"
	return num1 - num2

def multiply(num1: int, num2: int) -> int:
	"Returns the product of two numbers"
	return num1 * num2

def divide(num1: int, num2: int) -> float:
	"Returns the division of two numbers"
	if num2 == 0:
		raise ValueError("Cannot divide by zero")
	return num1 / num2

def power(base: int, exponent: int) -> Any:
	"Returns the exponentiation of a number"
	return base ** exponent

print(power(2, 10))