def format_names(persons:dict[str, str]) -> list[str]:
	"This function receives a dictionary with first and last names and returns a list with the full names with the first letter of each name capitalized"
	formatted_list = []
	for first, last in persons.items():
		formatted_list.append(first.capitalize() + " " + last.capitalize())
	return (formatted_list)