import sys

def main() -> int:
	"A program that receives a integer value and converts it to float"
	if (len(sys.argv) != 2):
		print(None)
		return 1
	try:
		print(float(sys.argv[1]))
	except ValueError:
		print("conversion impossible")
		return 1
	return 0

if __name__ == '__main__':
	sys.exit(main())