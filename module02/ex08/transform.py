import sys

def square_even_numbers(numbers: list[int]) -> list[int]:
	"A function that takes a list with integers as parameter and returns a new list with the square of the even numbers of that list"
	squared_numbers = [i * i for i in numbers if i % 2 == 0]
	return squared_numbers

def main() -> int:
	args = sys.argv
	if (len(args) != 2):
		print(None)
		return 0
	squared = []
	for item in args[1].split(" "):
		squared.append(int(item))
	print(f"Squared evens: {square_even_numbers(squared)}")
	return 0

if __name__ == '__main__':
	sys.exit(main())