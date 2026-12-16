from functools import reduce


STUDENTS = (
    {"name": "Анна", "age": 20, "grade": 4.5},
    {"name": "Борис", "age": 22, "grade": 3.8},
    {"name": "Виктор", "age": 19, "grade": 4.2},
    {"name": "Галина", "age": 21, "grade": 4.9},
    {"name": "Дмитрий", "age": 23, "grade": 3.5},
)


# Уровень 1
FORMAT = lambda field: lambda label: lambda students: map(
    lambda student: f"Имя: {student['name']}, {label}: {student[field]}",
    students,
)

GRADE_FORMAT = FORMAT("grade")("Оценка")


# Уровень 2
ABOVE = lambda field: lambda threshold: lambda students: filter(
    lambda student: student[field] > threshold, students
)

ABOVE_FOUR = ABOVE("grade")(4.0)


# Уровень 3
FOLD = lambda step: lambda initial: lambda items: reduce(
    lambda acc, item: step(acc)(item), items, initial
)

ACCUMULATE = lambda field: lambda pair: lambda student: (
    pair[0] + student[field],
    pair[1] + 1,
)

MEAN = lambda total: lambda count: reduce(
    lambda _, n: total / n,
    filter(bool, (count,)),
    None
)

APPLY_PAIR = lambda f: lambda pair: f(pair[0])(pair[1])

AVERAGE = lambda field: lambda students: APPLY_PAIR(MEAN)(
    FOLD(ACCUMULATE(field))((0, 0))(students)
)

AVERAGE_AGE = AVERAGE("age")


print("Уровень 1:", list(GRADE_FORMAT(STUDENTS)))
print("Уровень 2:", tuple(ABOVE_FOUR(STUDENTS)))
print("Уровень 3:", AVERAGE_AGE(ABOVE_FOUR(STUDENTS)))
