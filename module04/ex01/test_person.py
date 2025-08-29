from person import Person


def test_person_initialization() -> None:
    ""
    person = Person("Renato", 41)
    assert person.name == "Renato"
    assert person.age == 41
    person.birthday()
    assert person.age == 42
    person.birthday()
    assert person.age == 43
