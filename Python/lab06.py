# ## Библиотеки
# NumPy работает с массивами, Matplotlib строит графики, scikit-learn выполняет регрессию. math содержит математические функции, TensorFlow/Keras загружает данные и обучает нейросеть.
import math
import os
import subprocess
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

# ## Перевод температур
# Входные пары округлены до десятых. Сравниваем линейную регрессию с точными формулами °F = 1,8 × °C + 32 и K = (°F − 32) × 5/9 + 273,15.
def conversion(title, inputs, targets, formula, xlabel, ylabel):
    x = np.asarray(inputs, dtype=float)
    y = np.asarray(targets, dtype=float)
    model = LinearRegression().fit(x[:, None], y)
    grid = np.linspace(x.min() - 10, x.max() + 10, 161)
    predicted = model.predict(grid[:, None])
    expected = formula(grid)
    print(f"{title}: наклон {model.coef_[0]:.6f}, сдвиг {model.intercept_:.6f}")
    print(f"Средняя абсолютная ошибка: {np.mean(abs(predicted - expected)):.4f}")
    plt.figure(figsize=(8, 4))
    plt.plot(grid, expected, label="Точная формула", color="#244C77")
    plt.plot(grid, predicted, "--", label="Регрессия", color="#BF6D56")
    plt.scatter(x, y, label="Исходные пары", color="#27233A")
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.title(title)
    plt.tight_layout()
    plt.show()

conversion("Из Цельсия в Фаренгейт",
           [-40, -10, 0, 10, 22.2, 37, 100],
           [-40, 14, 32, 50, 72.0, 98.6, 212],
           lambda x: 1.8*x + 32, "°C", "°F")
conversion("Из Фаренгейта в кельвины",
           [-40, 0, 32, 50, 68, 98.6, 212],
           [233.2, 255.4, 273.2, 283.2, 293.2, 310.2, 373.2],
           lambda x: (x - 32)*5/9 + 273.15, "°F", "K")

# ## Подключение репозитория
# Переменная COURSE_REPO позволяет указать адрес нового репозитория для ПИ-321.
repo = os.environ.get("COURSE_REPO", "https://github.com/Ossoraa/Lavitskiy-Gleb-Maksimovich-PI-321.git")
repository = Path("course-repository")
if not repository.exists():
    result = subprocess.run(["git", "clone", "--depth", "1", repo, str(repository)], check=False)
    if result.returncode:
        print("Репозиторий пока недоступен. Остальные части можно запустить отдельно.")
if repository.exists():
    print("Файлы репозитория:", sorted(path.name for path in repository.iterdir() if not path.name.startswith(".")))

# ## Три типа диаграмм
# Столбчатая диаграмма показывает число книг, пончиковая — состав статусов, ящик с усами — разброс страниц.
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
axes[0].bar(["Проза", "Наука", "История"], [13, 9, 6], color="#244C77")
axes[0].set_title("Книги по жанрам")
axes[1].pie([12, 4, 12], labels=["Прочитано", "Читаю", "В планах"],
            autopct="%1.0f%%", wedgeprops={"width": 0.42},
            colors=["#426B57", "#E1B559", "#BBCDE1"])
axes[1].set_title("Статусы чтения")
axes[2].boxplot([[94, 135, 170, 182, 231], [102, 150, 210, 270, 345]])
axes[2].set_xticks([1, 2], ["Проза", "Наука"])
axes[2].set_ylabel("Страниц")
axes[2].set_title("Объём изданий")
fig.tight_layout()
plt.show()

# ## Модуль math
# Память телефона — 128 ГБ. Номер в журнале вводится при запуске.
print("e =", math.e)
print("π =", math.pi)
print("nan =", math.nan)
raw = input("Твой номер в журнале (Enter, чтобы пропустить): ").strip()
if raw:
    number = int(raw)
    if number <= 0:
        raise ValueError("Номер должен быть положительным.")
    print("Факториал:", math.factorial(number))
    print("НОД номера и 128:", math.gcd(number, 128))

# ## Кот в координатах
# Изображение собирается из геометрических фигур и отрезков.
from matplotlib.patches import Circle, Ellipse, Polygon

fig, ax = plt.subplots(figsize=(6, 5))
fur = "#4E596E"
ax.add_patch(Polygon([(-.94,.39),(-.83,1.30),(-.26,.78)], color=fur))
ax.add_patch(Polygon([(.94,.39),(.83,1.30),(.26,.78)], color=fur))
ax.add_patch(Polygon([(-.77,.68),(-.74,1.06),(-.47,.76)], color="#E39E9A"))
ax.add_patch(Polygon([(.77,.68),(.74,1.06),(.47,.76)], color="#E39E9A"))
ax.add_patch(Ellipse((0,0), 2.1, 1.65, color=fur))
for x in (-.43, .43):
    ax.add_patch(Ellipse((x,.16),.31,.24,color="#EED384"))
    ax.add_patch(Ellipse((x,.16),.083,.20,color="#232633"))
    for index in range(3):
        side = 1 if x > 0 else -1
        ax.plot([.62*side, 1.52*side], [-.24-index*.055, -.14-index*.17], color=fur, lw=2)
ax.add_patch(Polygon([(-.12,-.14),(.12,-.14),(0,-.27)], color="#E39E9A"))
ax.plot([-.19,0,.19],[-.37,-.29,-.37], color="#F1C4BC", lw=2)
ax.set(xlim=(-1.65,1.65), ylim=(-.92,1.4), aspect="equal")
ax.axis("off")
plt.show()

# ## Fashion-MNIST
# Используем штатное деление на обучающую и тестовую выборки. Нормируем пиксели, обучаем модель и показываем истинные и предсказанные классы.
from tensorflow import keras

names = ["Футболка", "Брюки", "Пуловер", "Платье", "Пальто",
         "Сандалия", "Рубашка", "Кроссовок", "Сумка", "Ботинок"]
print("Классы:", ", ".join(names))
keras.utils.set_random_seed(321)
(x_train, y_train), (x_test, y_test) = keras.datasets.fashion_mnist.load_data()
x_train = x_train.astype("float32") / 255
x_test = x_test.astype("float32") / 255
model = keras.Sequential([
    keras.Input(shape=(28, 28)),
    keras.layers.Flatten(),
    keras.layers.Dense(128, activation="relu"),
    keras.layers.Dense(len(names), activation="softmax"),
])
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(x_train, y_train, epochs=5, batch_size=128, validation_split=0.1, verbose=2)
_, accuracy = model.evaluate(x_test, y_test, verbose=0)
print(f"Точность на тестовой выборке: {accuracy:.1%}")
indexes = [np.flatnonzero(y_test == i)[0] for i in range(len(names))]
predictions = model.predict(x_test[indexes], verbose=0).argmax(axis=1)
fig, axes = plt.subplots(2, 5, figsize=(13, 6))
for ax, index, prediction in zip(axes.flat, indexes, predictions):
    ax.imshow(x_test[index], cmap="gray")
    ax.set_title(f"{names[y_test[index]]} → {names[prediction]}", fontsize=9)
    ax.axis("off")
fig.tight_layout()
plt.show()
