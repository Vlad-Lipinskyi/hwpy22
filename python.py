print("Завдання 1")
colors = {
    "red": (255, 0, 0),
    "green": (0, 128, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "black": (0, 0, 0),
    "white": (255, 255, 255),
    "gray": (128, 128, 128),
    "orange": (255, 165, 0),
    "purple": (128, 0, 128),
    "brown": (165, 42, 42),
    "pink": (255, 192, 203)
}

askColor = input("Введіть назву кольору (англійською): ")

if askColor in colors:
    print("RGB:", colors[askColor])
else:
    print("Колір не знайдено")


print("")
print("Завдання 2")
students = {
    "Ліпінський": 5,
    "Олійник": 3,
    "Сидоренко": 4,
    "Коваленко": 2,
    "Мельник": 5
}

goodGrades = {}

for name, grade in students.items():
    if grade == 4 or grade == 5:
        goodGrades[name] = grade

print(goodGrades)


print("")
print("Завдання 3")
weather = {
    "Київ": 12,
    "Львів": 10,
    "Одеса": 15,
    "Харків": 11,
    "Дніпро": 13
}

temps = weather.values()
averageTemperature = sum(temps) / len(temps)

print(f"Міста та їх температура: {weather}")
print(f"Середня температура: {averageTemperature}")