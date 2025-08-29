import sys

def is_positive(num: int) -> bool:
	"A function that returns true if a number is positive and false if it's zero or negative"
	if (num <= 0):
		return False
	else:
		return True

def main() -> int:
	"Prints True if the number passed as an argument is positive and false if it's zero or negative"
	args = sys.argv
	if (len(args) != 2):
		print(None)
		return 0
	converted_int = int(sys.argv[1])
	print(f"{is_positive(converted_int)}")
	return 0

if __name__ == '__main__':
	sys.exit(main())