import sys

def main() -> int:
	"Read a file descriptor and exhibit it's content"
	if (len(sys.argv) < 2):
		print("The program expects a filename")
		return 1
	try:
		with open(sys.argv[1], encoding="utf-8") as file:
			data_read = file.read()
		print(data_read, end="")
	except FileNotFoundError:
		print("Error: File not found.")
		return 1
	except IsADirectoryError:
		print("Error: Argument is a directory.")
		return 1
	except Exception as e:
		print(f"Error: {type(e).__name__}")
	
	return 0
	
if __name__ == '__main__':
	sys.exit(main())