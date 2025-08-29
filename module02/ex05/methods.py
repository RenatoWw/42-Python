import sys

def main() -> int:
	"Receive a string as a parameter and check if it's uppercase, numeric, ascii or alphanum, printing True or False"
	args = sys.argv
	if (len(args) != 2):
		print(None)
		return 0
	print(f'São maísculas? {args[1].isupper()}')
	print(f'É númerico? {args[1].isnumeric()}')
	print(f'É ascii? {args[1].isascii()}')
	print(f'É alfanumérico? {args[1].isalnum()}')
	return 0

if __name__ == '__main__':
	sys.exit(main())