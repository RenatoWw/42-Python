import sys

def downcase_it(string: str) -> str:
	"A function that returns a copy of a string in lowercase letters"
	return string.lower()

def main() -> int:
	args = sys.argv[1:]
	if (len(sys.argv) < 2):
		print(None)
		return 0
	for arg in args:
		print(downcase_it(arg))
	return 0

if __name__ == '__main__':
	sys.exit(main())