from task1 import ME, CLASSMATE, Student


def own_attributes(cls):
    return {name: ("<method>" if callable(value) else value)
            for name, value in vars(cls).items() if not name.startswith("__")}


def main():
    first = Student(*ME)
    second = Student(*CLASSMATE)

    print("1) college через клас і через обʼєкти")
    print("Student.college  =", Student.college)
    print("first.college    =", first.college)
    print("second.college   =", second.college)

    print("\n2) змінюємо college лише в першого обʼєкта")
    first.college = "Another college"
    print("Student.college  =", Student.college)
    print("first.college    =", first.college)
    print("second.college   =", second.college)

    print("\n3) де що зберігається")
    print("first.__dict__   =", first.__dict__)
    print("second.__dict__  =", second.__dict__)
    print("Student (без __) =", own_attributes(Student))

    print("\n4) видаляємо атрибут екземпляра: знову видно значення класу")
    del first.college
    print("first.college    =", first.college)

    print("\n5) лічильник")
    print("Student.count    =", Student.count)
    Student("Test", "Student", "PZ-11", 2007)
    print("після ще одного  =", Student.count)


if __name__ == "__main__":
    main()