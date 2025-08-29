import sys

def shrink(string: str) -> str:
	"A function that shrinks a string to eight characters"
	newstr = string[0:8]
	return newstr

def enlarge(string: str) -> str:
	"A function that inserts Z's into a string until it reaches eight characters"
	strlen = len(string)
	newstr = string[0:strlen]
	for char in range(strlen, 8):
		newstr += 'Z'
	return newstr

def main() -> int:
	args = sys.argv[1:]
	if (len(sys.argv) < 2):
		print(None)
		return 0
	for arg in args:
		if (len(arg) == 8):
			print(arg)
		elif (len(arg) > 8):
			print(shrink(arg))
		elif (len(arg) < 8):
			print(enlarge(arg))
	return 0

if __name__ == '__main__':
	sys.exit(main())
