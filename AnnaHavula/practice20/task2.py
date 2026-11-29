from task1 import LEADER, ME, GroupLeader, Person, Student

CLASSES = [Person, Student, GroupLeader]


def yes_no(value):
    return "True" if value else "False"


def print_table(title, row_header, rows, columns):
    width = max(len(row_header), *(len(label) for label, _ in rows)) + 2
    col = max(len(name) for name in columns) + 2
    print(title)
    print(f"{row_header:<{width}}" + "".join(f"{name:<{col}}" for name in columns))
    for label, values in rows:
        print(f"{label:<{width}}" + "".join(f"{value:<{col}}" for value in values))
    print()


def main():
    objects = [
        ("person", Person(ME[0], ME[1])),
        ("student", Student(*ME)),
        ("leader", GroupLeader(*LEADER)),
    ]
    names = [cls.__name__ for cls in CLASSES]

    print_table("isinstance(object, Class)", "object",
                [(label, [yes_no(isinstance(obj, cls)) for cls in CLASSES])
                 for label, obj in objects],
                names)

    print_table("issubclass(Class, Class)", "class",
                [(a.__name__, [yes_no(issubclass(a, b)) for b in CLASSES])
                 for a in CLASSES],
                names)

    print("GroupLeader.__mro__:")
    for number, cls in enumerate(GroupLeader.__mro__, 1):
        owns = "describe() defined here" if "describe" in vars(cls) else ""
        print(f"  {number}. {cls.__name__:<12}{owns}")
    print()
    print("MRO as names:", " -> ".join(cls.__name__ for cls in GroupLeader.__mro__))


if __name__ == "__main__":
    main()