def average(info:dict[str, int]) -> float:
	"This function receives a dictionary with names and grades and returns the class average grade"
	if (len(info) == 0):
		return 0
	totalgrade = 0
	for name, grade in info.items():
		totalgrade += grade
	return totalgrade / len(info)