groupmates = [
  {
    "name": "Никита",
    "surname": "Большедонов",
    "exams": ["Информатика", "ЭЭиС", "Web"],
    "marks": [4, 3, 5]
  },
  {
    "name": "Константин",
    "surname": "Леденов",
    "exams": ["История", "АиГ", "КТП"],
    "marks": [4, 4, 4]
  },
  {
    "name": "Кирилл",
    "surname": "Смирнов",
    "exams": ["Философия", "ИС", "КТП"],
    "marks": [5, 5, 5]
  }
]

# Функция для красивого вывода списка студентов
def print_students(students):
    # Печатаем "шапку" таблицы
    print("Имя".ljust(15), "Фамилия".ljust(10), "Экзамены".ljust(30), "Оценки".ljust(20))
    # Проходим по каждому студенту в списке и печатаем его данные
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))

# Вызываем функцию, передавая ей весь список groupmates
print_students(groupmates)
# Новая функция для фильтрации по среднему баллу
def filter_students_by_avg_mark(students, avg_mark_filter):
    filtered_students = [] # Создаем пустой список для подходящих студентов
    for student in students:
        marks = student["marks"] # Получаем список оценок студента
        avg_mark = sum(marks) / len(marks) # Считаем средний балл
        # Если средний балл студента выше заданного, добавляем его в новый список
        if avg_mark > avg_mark_filter:
            filtered_students.append(student)
    return filtered_students # Возвращаем отфильтрованный список

# Основная часть программы
avg = float(input("Введите средний балл для фильтрации: ")) # Просим пользователя ввести число

# Фильтруем студентов
filtered_group = filter_students_by_avg_mark(groupmates, avg)

# Выводим результат
print("\nСтуденты со средним баллом выше", avg, ":\n")
print_students(filtered_group)