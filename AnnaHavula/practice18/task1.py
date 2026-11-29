from datetime import date


class Student:
    college = "FKTBP VNU"
    count = 0

    def __init__(self, name, surname, group, birth_year):
        self.name = name
        self.surname = surname
        self.group = group
        self.birth_year = birth_year
        Student.count += 1

    def full_name(self):
        return f"{self.name} {self.surname}"

    def age(self, year):
        if year < self.birth_year:
            raise ValueError(f"year {year} is before birth year {self.birth_year}")
        return year - self.birth_year

    def card(self, year=None):
        if year is None:
            year = date.today().year
        lines = [self.full_name(),
                 f"group: {self.group}",
                 f"age in {year}: {self.age(year)}"]
        width = max(19, *(len(line) for line in lines))
        border = "+" + "-" * (width + 2) + "+"
        body = [f"| {line:<{width}} |" for line in lines]
        return "\n".join([border, *body, border])

ME = ("Anna", "Havula", "IT-32", 2009)
CLASSMATE = ("Nastya", "Zackharckhuk", "IT-32", 2008)
YEAR = 2026


def main():
    me = Student(*ME)
    classmate = Student(*CLASSMATE)

    print(me.card(YEAR))
    print(classmate.card(YEAR))
    print()
    print(me.full_name(), "->", me.age(YEAR))
    print(classmate.full_name(), "->", classmate.age(YEAR))


if __name__ == "__main__":
    main()